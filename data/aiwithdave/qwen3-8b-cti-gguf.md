# aiwithdave/Qwen3-8B-CTI-GGUF

## Resumen

Qwen3-8B-CTI-GGUF es una cuantización en formato GGUF del modelo Qwen3-8B adaptado mediante LoRA a tareas de inteligencia de amenazas (cyber threat intelligence, CTI). El adaptador original fue entrenado por Fractalyze sobre el modelo base Qwen3-8B de Alibaba, y esta versión ha sido fusionada, convertida y cuantizada por el usuario aiwithdave para su uso en llama.cpp, LM Studio y Ollama. El modelo está especializado en dos tareas concretas: clasificar descripciones de vulnerabilidades según el tipo de debilidad (CWE) y generar vectores de severidad CVSS 3.1.

La relevancia de esta ficha radica en que ofrece una alternativa local y privada para equipos de seguridad que necesitan etiquetar vulnerabilidades sin enviar descripciones potencialmente sensibles a servicios en la nube. Con aproximadamente 8.190 millones de parámetros, el modelo puede ejecutarse en hardware de consumo, y su autor reporta una mejora sustancial frente al Qwen3-8B original en tareas de clasificación CWE (65,5 % frente a 41,8 % en BF16).

El modelo se distribuye en cinco archivos GGUF (BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con tamaños que van de 5,0 GB a 16,4 GB, bajo licencia Apache-2.0. No es un lanzamiento oficial ni de Fractalyze ni del equipo de Qwen; se trata de una conversión comunitaria de un adaptador LoRA previamente publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (configuración recomendada en el ejemplo de ejecución; el modelo base Qwen3-8B admite ventanas mayores, pero no se documenta un valor específico para esta variante) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8.190 mill millones de parámetros, al que se le aplicó un adaptador LoRA entrenado por Fractalyze sobre preguntas de seguridad con etiquetas provenientes de catálogos públicos (principalmente NVD). El adaptador se entrenó exclusivamente en las tareas de identificación de CWE y evaluación de severidad CVSS 3.1, lo que explica la mejora en estas tareas y el posible detrimento en otras capacidades, como evidencia el hecho de que Fractalyze reporta que el nombrado de actores de amenazas empeoró con el entrenamiento.

La fusión se realizó con PEFT mediante `merge_and_unload()` en BF16, seguida de conversión y cuantización con llama.cpp (commit `46974534e211561782ef15fe145db495d09871de`). No se utilizó matriz de importancia (importance matrix) en el proceso de cuantización. El autor realizó la conversión en dos máquinas distintas (una en la nube y otra doméstica) y los cinco archivos resultaron idénticos byte a byte, con las sumas SHA-256 publicadas en la model card.

## Capacidades

- Generacion de texto especializada en descripciones de vulnerabilidades software.
- Clasificacion de debilidades en categorias CWE (Common Weakness Enumeration).
- Generacion de vectores de severidad CVSS 3.1 con sus ocho métricas.
- Razonamiento con etiquetas think habilitables (`--reasoning on`), útil para seguir un proceso antes de emitir la respuesta final.
- Modo conversacional compatible con endpoints de generación de texto.
- Ejecucion local y privada mediante llama.cpp, LM Studio y Ollama.
- Cuantizacion para reducir requisitos de memoria manteniendo calidad aceptable (Q8_0 y Q4_K_M verificados en la prueba de seguridad).

## Casos de uso

- Triaje local de vulnerabilidades: el modelo permite clasificar descripciones de CVE en CWE sin salida a red, útil en entornos regulados o con políticas estrictas de privacidad.
- Priorizacion de parches en un SOC: con la generación de vectores CVSS 3.1, los equipos pueden ordenar vulnerabilidades por severidad de forma automática y reducir el volumen de ticket manual.
- Analisis masivo de boletines de seguridad: al ejecutarse en GGUF con llama.cpp, puede procesar lotes de descripciones con un throughput aceptable en una sola GPU, como los 8 requests simultáneos reportados en la evaluación del autor.
- Enriquecimiento de bases de datos internas de vulnerabilidades: añadir campos CWE y CVSS a registros existentes que carezcan de etiquetas, usando el modelo como paso off-line.
- Investigacion en seguridad defensiva: el autor lo orienta a usos defensivos, sirviendo como componente base para proyectos que requieran clasificar amenazas sin depender de APIs de terceros.
- Asistente de revision de codigo y drivers (con cautela): el ejemplo de la model card muestra que puede identificar debilidades en parches de kernel (por ejemplo, CWE-787 en un caso de validación de tamaño de binario TA), siempre que se verifique la salida contra el catálogo oficial.

## Benchmarks y rendimiento

Los datos provienen de una prueba ciega del autor sobre 400 CVE publicados entre septiembre de 2024 y noviembre de 2025, posteriores al corte de entrenamiento del adaptador. Las etiquetas de referencia son las de NVD (CWE y vector CVSS 3.1). Configuración: thinking activado, temperatura 0, hasta 4.096 tokens nuevos, 8 peticiones simultáneas sobre una NVIDIA L40S.

| Modelo | CWE exacto | Metricas CVSS correctas | Vector CVSS exacto | Vector invalido o ausente |
|---|---:|---:|---:|---:|
| Qwen3-8B, BF16 | 41,8 % | 66,6 % | 20,0 % | 75 de 400 |
| Este modelo, BF16 | 65,5 % | 86,9 % | 41,2 % | 2 de 400 |
| Este modelo, Q8_0 | 65,8 % | 86,4 % | 42,8 % | 4 de 400 |
| Este modelo, Q4_K_M | 64,8 % | 84,9 % | 36,0 % | 9 de 400 |

Diferencia del adaptador frente a Qwen3-8B BF16: +23,8 puntos en CWE, con un intervalo de confianza del 95 % de +18,5 a +29,0. La cuantización Q4_K_M frente a BF16 supone -0,8 puntos en CWE (-4,0 a +2,2) y -2,0 en métricas CVSS (-3,8 a -0,2). El autor advierte de que gran parte de la ganancia en CVSS procede de que Qwen3-8B original producía vectores inválidos (75 de 400) y de que el 87 % de métricas CVSS correctas debe leerse con cautela, ya que responder siempre con el valor más común de cada métrica daría un 71 %.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,4 GB para BF16, 8,7 GB para Q8_0, 6,7 GB para Q6_K, 5,9 GB para Q5_K_M y 5,0 GB para Q4_K_M (tamaños declarados en la model card).
- GPU recomendadas: ninguna específica en la documentación; la evaluación del autor se realizó en una NVIDIA L40S. Por tamaño de pesos, cabe en RTX 4090 (24 GB) incluso en BF16, y en tarjetas de 8–12 GB si se usa Q4_K_M o Q8_0.
- Compatibilidad con GPU de consumo: sí; Q4_K_M (5,0 GB) es apta para GPU de 8 GB y superiores, y BF16 para GPU de 24 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y Ollama, según los tags del repositorio. Comando de ejemplo: `llama-server -hf aiwithdave/Qwen3-8B-CTI-GGUF:Q4_K_M --jinja --reasoning on -c 8192`.
- Latencia y throughput estimados: no disponibles de forma numérica. La configuración de evaluación fue de 8 peticiones concurrentes con hasta 4.096 tokens nuevos en una L40S, sin cifras de tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CWE exacto (prueba del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B (BF16) | 8.190 M | no disponible | 41,8 % | Apache-2.0 | Hugging Face |
| Este modelo (Qwen3-8B-CTI-GGUF, BF16) | 8.190 M | 8.192 en config. recomendada | 65,5 % | Apache-2.0 | Hugging Face (GGUF) |
| Fractalyze/Qwen3-8B-CTI-LoRA | 8.190 M (base) + LoRA | no disponible | no disponible (no probado en la prueba publicada) | Apache-2.0 | Hugging Face (adaptador LoRA sin fusionar) |

## Limitaciones y advertencias

- Aproximadamente uno de cada tres resultados de CWE era incorrecto en la prueba del autor: debe verificarse toda salida contra el catálogo de origen.
- Sesgos y errores derivados del etiquetado NVD: parte de la mejora proviene de aprender cómo etiqueta NVD, lo que puede trasladar errores o criterios del catálogo.
- El modelo solo se ha documentado para inglés (`en`); no se garantiza calidad en otros idiomas.
- Fractalyze reporta que el nombrado de actores de amenazas empeoró tras el entrenamiento del adaptador; no se debe confiar en esa capacidad.
- No se han probado técnicas ATT&CK, mitigaciones ni atribución de amenazas con este modelo.
- El test se limitó a 400 CVE y cada modelo se ejecutó una sola vez, por lo que las cifras tienen un margen de variabilidad amplio (los propios intervalos de confianza lo reflejan).
- Licencia Apache-2.0: permite uso comercial, pero obliga a incluir la licencia y los avisos; además, el modelo no está respaldado ni certificado por MITRE (titular de la marca CWE) ni por NVD.
- No es un lanzamiento oficial de Fractalyze ni del equipo de Qwen; se trata de una fusión y cuantización comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aiwithdave/Qwen3-8B-CTI-GGUF
- Adaptador LoRA original: https://huggingface.co/Fractalyze/Qwen3-8B-CTI-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
