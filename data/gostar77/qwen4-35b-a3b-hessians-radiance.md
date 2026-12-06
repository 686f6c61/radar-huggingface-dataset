# gostar77/qwen4-35b-a3b-hessians-radiance

## Resumen

Qwen4-35B-A3B Hessians Radiance no es un modelo de lenguaje en sentido estricto, sino un conjunto de matrices de calibración (matrices de Gram, H = XᵀX) para el proceso de cuantización GPTQ del modelo Qwen/Qwen4-35B-A3B. Lo publica el usuario gostar77 y contiene las estadísticas de activación de segundo orden de cada capa lineal cuantizable del modelo base, capturadas sobre los pesos en BF16 mediante el motor radiance. Su función es servir como calibración reutilizable para herramientas como rad-convert, de modo que cualquiera pueda reproducir o generar nuevas cuantizaciones del modelo sin recalcular las matrices desde cero.

El artefacto ocupa 17,2 GB en el repositorio y se organiza en ficheros binarios por capa y por tipo de linear (atención, SSM, expertos enrutados y experto compartido), con un formato propio denominado RADGRAM2. La calibración se realizó con un corpus de 2.439.853 tokens en 907 documentos, generado a partir de prompts reales de conjuntos de datos públicos y respuestas sintetizadas por el propio Qwen4-35B-A3B con distintos niveles de esfuerzo de razonamiento.

Es relevante porque la cuantización de modelos MoE grandes depende críticamente de la calidad de las matrices de Hessiano, y disponer de ellas de forma abierta reduce el coste computacional y facilita la reproducibilidad de las cuantizaciones derivadas (IQ5R e IQ6R publicadas por el mismo autor). La licencia es Apache 2.0, aunque el corpus de calibración no se redistribuye por las licencias heterogéneas de sus fuentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matrices de calibración (Gram, H = XᵀX) para GPTQ sobre Qwen4-35B-A3B (modelo base MoE con SSM) |
| Parámetros totales | No disponible (el artefacto no es un modelo; el base Qwen4-35B-A3B tiene 35B según su nombre) |
| Parámetros activos | No disponible (modelo base MoE A3B, ~3B activos según nomenclatura) |
| Longitud de contexto | No disponible (corpus de calibración con documentos de hasta 20.796 tokens) |
| Tipos de cuantización | Calibración para GPTQ; orientada a cuantizaciones IQ5R e IQ6R del modelo base |
| Idiomas soportados | No disponible (el corpus incluye 65+ idiomas vía Aya y Wikipedia en 15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | RADGRAM2 (cabecera de 32 bytes + K×K f32 little-endian), además de .safetensors y .bin/.tar |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo: registra las matrices de Gram de entrada (H = XᵀX, hasta una escala positiva) de cada linear cuantizado del modelo Qwen4-35B-A3B, capturadas sobre los pesos en BF16 con el motor radiance (opciones `--calib-corpus` / `--calib-dir`, en TP2 sobre dos R9700). Cubre las 40 capas del tronco con lineales de atención (attn_qg, attn_k, attn_v, attn_output), SSM (ssm_inz, ssm_out) y feed-forward (ffn_gate_up_exps, ffn_down_exps, ffn_gate_up_shexp), además de la entrada del lm_head. Para los expertos enrutados se guarda una Gram por capa para gate/up (todos los expertos leen la misma entrada) y una Gram agrupada por capa para down, complementada con un tar por capa que contiene una Gram individual por experto (256 por capa).

El corpus de calibración consta de 2.439.853 tokens en 907 documentos (hasta 20.796 tokens cada uno). Los prompts provienen de conjuntos públicos y las respuestas las generó el propio Qwen4-35B-A3B a temperatura 0,8 y top-p 0,95, con esfuerzos de razonamiento none, low, high y xhigh, ejecutándose como contenedor StillDeadcode IQ8R. Cada documento se renderiza con la plantilla de chat del modelo, incluyendo bloques de razonamiento, definiciones de herramientas, llamadas y resultados. Las fuentes incluyen WildChat-1M (224), UltraChat-200k (48), no_robots (56), OpenCodeReasoning (64), Magicoder-OSS-Instruct (64), trayectorias SWE-agent (56), hermes-function-calling/func-calling/glaive (88) más JSON-mode agentic (32), OpenR1-Math (64), OpenThoughts (48), Aya (88) y Wikipedia en 15 idiomas (75). Un 20 % disjunto de cada fuente (223 documentos, 652K tokens) se reservó para la evaluación KL en los repositorios de modelos. La cobertura de expertos enrutados es de una mediana de 67.764 filas por experto (35 de 10.240 expertos; 2 nunca se enrutaron). El formato RADGRAM2 define una cabecera de 32 bytes con los campos `RADGRAM2`, K (u32), rank (u32), filas de activación acumuladas (u64), dominio (u32, 0 = activación propia del modelo) y padding (u32).

## Capacidades

- Almacenamiento de estadísticas de calibración de segundo orden por capa y tipo de linear para GPTQ.
- Reutilización directa con `rad-convert` mediante `calib=$CALIB` en una receta.
- Lectura por cualquier herramienta que implemente el formato RADGRAM2.
- Soporte de Gram por experto individual (tar por capa) y Gram agrupada por capa como respaldo.
- Cobertura del tronco completo (40 capas) incluyendo lineales de atención, SSM y feed-forward.
- Inclusión de la entrada del lm_head para la cuantización de la cabeza de salida.
- Trazabilidad de procedencia mediante el campo de filas acumuladas y el dominio.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código ni tool calling por sí mismo.

## Casos de uso

- Reproducción de cuantizaciones IQ5R e IQ6R: usar las Gram como calibración en `rad-convert` para regenerar las cuantizaciones publicadas por el mismo autor y verificar su equivalencia bit a bit con los scripts incluidos en `method/`.
- Generación de nuevas cuantizaciones GPTQ del modelo base: aplicar las Gram a recetas alternativas para producir variantes con distintos niveles de precisión sin recalcular los Hessianos, ahorrando el coste de ejecutar el corpus completo sobre el modelo en BF16.
- Investigación en cuantización de MoE: analizar el efecto de la calibración por experto frente a la agrupada por capa, usando los tars de Gram individuales para estudiar la varianza entre expertos y su impacto en el error de cuantización.
- Evaluación de la calidad de calibración: emplear el conjunto reservado (223 documentos, 652K tokens) para medir la divergencia KL de cuantizaciones derivadas y comparar estrategias de calibración.
- Integración en pipelines de despliegue: alimentar herramientas que lean RADGRAM2 para producir pesos cuantizados destinados a servidores de inferencia, reduciendo el tiempo de preparación de artefactos.
- Estudio de corpus de calibración multilingüe: reutilizar la metodología y las fuentes descritas (Aya, Wikipedia en 15 idiomas) para construir corpus de calibración propios y comparar su efecto en la fidelidad de la cuantización.
- Auditoría de reproducibilidad: verificar el SHA-256 del corpus y los scripts de reconstrucción para validar que una cuantización de terceros se generó con la misma calibración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación KL sobre un conjunto reservado del 20 % (223 documentos, 652K tokens) en los repositorios de los modelos derivados, pero no incluye cifras en el contenido proporcionado.

## Requisitos de hardware

- Espacio en disco: 17,2 GB para el repositorio completo; los tars de expertos deben extraerse en el mismo directorio plano, lo que incrementa el espacio temporal necesario.
- VRAM para inferencia: no aplica directamente, ya que el artefacto no es un modelo; para usar las Gram con `rad-convert` se requiere memoria suficiente para cargar las matrices K×K en f32 (K depende de la dimensión de cada linear, hasta el tamaño de la capa oculta del modelo base).
- GPU recomendadas: no disponible para el artefacto; la captura se realizó en TP2 sobre dos R9700.
- ¿Cabe en GPU de consumo? Las matrices de calibración pueden procesarse en CPU o en GPU de consumo si la herramienta de conversión lo permite, pero no se especifican requisitos concretos.
- Opciones de despliegue: `rad-convert` (herramienta de referencia); cualquier lector que implemente RADGRAM2.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamaño | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gostar77/qwen4-35b-a3b-hessians-radiance | Calibración GPTQ (Gram) | 17,2 GB | RADGRAM2, safetensors, bin/tar | Apache 2.0 | Hugging Face |
| gostar77/qwen4-35b-a3b-iq5r-df2-radiance | Cuantización IQ5R del modelo base | No disponible | No disponible | No disponible | Hugging Face |
| gostar77/qwen4-35b-a3b-iq6r-df2-radiance | Cuantización IQ6R del modelo base | No disponible | No disponible | No disponible | Hugging Face |
| StillDeadcode/qwen4-35b-a3b-iq8r-rtn | Cuantización IQ8R del modelo base | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para inferencia directa ni para tareas de generación, razonamiento o tool calling.
- El corpus de calibración no se redistribuye por las licencias heterogéneas de sus fuentes (CC-BY-NC-4.0 para no_robots, ODC-BY para WildChat, CC-BY-SA para Wikipedia), lo que limita la reproducibilidad completa a partir del artefacto.
- Las Gram dependen del modelo base Qwen4-35B-A3B en BF16 y de la plantilla de chat concreta; su reutilización con otro modelo o plantilla puede degradar la calidad de la cuantización.
- Dos de los 10.240 expertos nunca se enrutaron durante la calibración, por lo que su Gram individual no está disponible y se recurre a la agrupada por capa.
- La cobertura por experto es desigual (mediana de 67.764 filas), lo que puede introducir sesgo en la calibración de expertos poco activados.
- El formato RADGRAM2 es propio y requiere herramientas compatibles; no es un estándar ampliamente adoptado.
- No se han publicado métricas de calidad de las cuantizaciones derivadas en la información disponible, por lo que no puede verificarse el impacto real de esta calibración.
- La licencia Apache 2.0 cubre el artefacto, pero el uso comercial de las cuantizaciones derivadas queda sujeto a la licencia del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-hessians-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización IQ5R derivada: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-df2-radiance
- Cuantización IQ6R derivada: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-df2-radiance
- Contenedor IQ8R de referencia: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
