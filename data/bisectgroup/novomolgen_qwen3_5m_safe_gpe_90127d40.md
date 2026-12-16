# bisectgroup/NovoMolGen_qwen3_5m_safe_gpe_90127d40

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico de tipo causal (arquitectura Qwen3) entrenados bajo parametrizacion muP (maximal-update parameterization) para la generacion de moleculas representadas como cadenas de texto (SMILES u otro lenguaje quimico). El checkpoint `NovoMolGen_qwen3_5m_safe_gpe_90127d40` es una variante pequena con 4.922.304 parametros totales y `d_model = 192`, publicada por el usuario `bisectgroup` bajo licencia Apache-2.0.

El modelo resuelve el problema del diseno generativo de moleculas: dado un prefijo o condicion quimica, predice secuencias validas de atomos y enlaces. Su relevancia practica reside en que permite generar candidatos quimicos de forma rapida y barata en pipelines de descubrimiento de farmacos o materiales, aunque su tamano reducido limita la calidad frente a LLMs generalistas.

Un detalle tecnico critico es que el modelo fue entrenado con muP usando `d_base = 384`; como este checkpoint tiene `d_model = 192`, debe aplicarse un multiplicador de readout `logit_mult = 384/192 = 2` al muestrear. Cargarlo directamente con `AutoModelForCausalLM` sin ese ajuste produce una temperatura efectiva incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (familia NovoMolGen, entrenado con muP) |
| Parametros totales | 4.922.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de lenguaje quimico, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer causal decoder-only) adaptada al dominio quimico mediante la libreria interna NovoMolGen. El entrenamiento emplea parametrizacion muP con ancho base `d_base = 384`, lo que permite escalar hiperparametros entre variantes de distinto tamano. Para este checkpoint de `d_model = 192`, el readout de logits debe multiplicarse por `384 / 192 = 2`; la funcion `load_novomolgen` instala automaticamente un hook que aplica este factor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `safe_gpe` del nombre sugiere un filtrado de seguridad en la generacion, pero la model card no detalla el procedimiento.

## Capacidades

- Generacion de texto en el dominio quimico (secuencias de moleculas tipo SMILES).
- Modelado de lenguaje causal autoregresivo entrenado con muP.
- Generacion condicionada por prefijo (prompt quimico).
- No se documentan capacidades de razonamiento general, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (dominio quimico, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: dado un prefijo estructural, el modelo completa secuencias de atomos y enlaces para producir bibliotecas de candidatos que luego se filtran por docking o ADMET.
- Filtrado de seguridad quimica en pipelines generativos: el sufijo `safe_gpe` indica un checkpoint orientado a evitar la generacion de compuestos peligrosos o no deseados, util como capa de control en sistemas de generacion molecular.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para preentrenar o aumentar datasets de regresores de solubilidad, toxicidad o afinidad.
- Exploracion de espacio quimico en investigacion academica: por su tamano (4,9 M parametros) puede ejecutarse en CPU o GPU de consumo para experimentos de bajo coste en laboratorios con recursos limitados.
- Prototipado de pipelines NovoMolGen: sirve como checkpoint de referencia para validar la integracion con `load_novomolgen` y la carga via `download_revision` antes de escalar a variantes mayores.
- Generacion condicionada en entornos de investigacion con requisitos de reproducibilidad: al estar bajo Apache-2.0 y publicarse en safetensors, puede integrarse en flujos academicos con trazabilidad de pesos.
- Integracion en servidores de inferencia compatibles con TGI: los tags `text-generation-inference` y `endpoints_compatible` indican despliegue directo en infraestructura Hugging Face, util para exponer un endpoint interno de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-20 MB en fp32 para los 4,9 M parametros, mas overhead de activaciones y tokenizador. Cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobredimensionada.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna y tambien en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el factor muP); compatible con `text-generation-inference` segun los tags del Hub. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, la familia NovoMolGen incluye variantes con `d_model` distinto (por ejemplo, `d_model = 384`, donde `logit_mult = 1`), pero no se han proporcionado cifras de rendimiento para comparar.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m (este) | 4,92 M | no disponible | Apache-2.0 | d_model=192, logit_mult=2 |
| Otras variantes NovoMolGen | no disponible | no disponible | Apache-2.0 | d_model distinto, requieren logit_mult propio |
| Alternativas generalistas | no disponible | no disponible | no disponible | no comparable en dominio quimico |

## Limitaciones y advertencias

- Riesgo de generar moleculas quimicamente invalidas o no sintetizables: no se documenta validacion post-generacion ni garantia de validez SMILES.
- El checkpoint debe cargarse con `load_novomolgen`; usar `AutoModelForCausalLM` directo produce una temperatura efectiva incorrecta por el factor muP (`logit_mult = 2`), lo que degrada la calidad del muestreo.
- Tamano muy reducido (4,9 M parametros): la calidad de generacion sera limitada frente a modelos quimicos de mayor escala; no apto para produccion sin validacion experimental.
- No se documenta el procedimiento de seguridad asociado a `safe_gpe`; no debe asumirse que filtra todos los compuestos peligrosos.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera de distribucion.
- Aunque la licencia Apache-2.0 permite uso comercial, la ausencia de benchmarks y de documentacion de entrenamiento impide garantizar idoneidad en produccion.
- El repo ocupa 0,3 GB pese a los 4,9 M parametros, probablemente por ficheros auxiliares; verificar contenido antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_safe_gpe_90127d40
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
