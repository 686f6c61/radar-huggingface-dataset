# ahmedashraaff/daftar-ask-functiongemma-270m

## Resumen

Daftar Ask es un modelo derivado de `google/functiongemma-270m-it` publicado por el usuario ahmedashraaff, ajustado para convertir preguntas sobre gastos personales en un formulario estructurado. Esta diseñado para Daftar, una aplicación de seguimiento de gastos que funciona en el teléfono, y acepta consultas en arabe egipcio, ingles, mezcla de ambos o "franco" (arabe escrito con caracteres latinos).

El modelo es relevante porque cubre una tarea muy restringida, con salida controlada por gramatica: en las pruebas del autor, el fichero Q4_K_M obtiene 200 respuestas correctas de 248 preguntas nuevas, con 12 rechazos y 36 errores. Es un modelo muy pequeno, de 268.098.176 parametros, lo que permite ejecutarlo en dispositivos con recursos limitados.

No hay publicacion de benchmarks genericos como MMLU, HumanEval o GSM8K; las unicas metricas disponibles son las de las pruebas especificas del autor sobre su tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer de solo texto, segun metadatos del Hub) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; cuantizacion concreta `Q4_K_M` presente en el repo (tamano total del repo: 1,4 GB) |
| Idiomas soportados | ar, en (incluye arabe egipcio, ingles, mezcla y franco) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it` y, segun la model card, todos los pesos fueron ajustados mediante fine-tuning. No se detalla en la informacion disponible la arquitectura completa del modelo base ni sus datos de entrenamiento originales; los metadatos del Hub indican simplemente `architectures: gemma3_text`.

El ajuste se realizo sobre 14.000 preguntas inventadas orientadas a la tarea de extraccion de campos de gasto (`kind`, `category`, `when`). No se mencionan tecnicas de RLHF, DPO ni innovaciones tecnicas adicionales. La salida del modelo se restringe con una gramatica incluida en el repositorio de Daftar, lo que permite rechazar respuestas por debajo de un umbral de confianza del 95 %, segun los resultados reportados.

## Capacidades

- Generacion de texto conversacional orientada a una tarea concreta: transformar preguntas sobre gastos en un formulario corto y estructurado.
- Comprension de consultas en arabe egipcio, ingles, mezcla de ambos y franco.
- Soporte de tool calling / function calling heredado del modelo base FunctionGemma.
- Salida estructurada con campos como `kind`, `category` y `when`, guiada por gramatica.
- Capacidad de rechazo o abstención cuando la confianza es baja (segun la tabla de pruebas del autor).
- Entrenado explicitamente para finanzas personales y registro de gastos.
- No se dispone de informacion sobre vision, audio, modo thinking o razonamiento multi-paso.

## Casos de uso

- Registro de gastos desde lenguaje natural: un usuario pregunta o describe "El almuerzo me costo 80 libras" y el modelo lo convierte en un formulario estructurado con categoria y fecha.
- Aplicacion movil offline de finanzas personales: al tener 268 millones de parametros y una cuantizacion Q4_K_M, puede desplegarse localmente en el telefono para procesar consultas sin enviar datos financieros a la nube.
- Consultas sobre el historial de gastos: preguntas como "El almuerzo me costo cuanto la semana pasada?" se traducen a filtros estructurados que la app ejecuta sobre su base de datos.
- Poblacion de formularios para usuarios que hablan arabe egipcio o franco: permite que usuarios que escriben en dialectos o transliteracion latina registren gastos sin adaptar su lenguaje.
- Asistente de categorizacion automatica de compras: clasificacion de transacciones en categorias predefinidas a partir de textos cortos generados por el usuario.
- Validacion y rechazo de entradas ambiguas: con la gramatica y umbral de confianza del 95 %, el modelo puede solicitar aclaracion en lugar de crear un registro erroneo, lo que reduce errores en produccion.
- Integracion en pipelines de agentes con function calling: el modelo base FunctionGemma permite invocar herramientas en un asistente financiero personal.

## Benchmarks y rendimiento

Solo hay resultados de las pruebas propias del autor sobre la tarea de la aplicacion, con el fichero Q4_K_M y la gramatica del repositorio de Daftar:

| Prueba | Correctas | Rechazos | Errores |
|---|---:|---:|---:|
| 248 preguntas nuevas | 200 | 12 | 36 |
| Igual, rechazando por debajo de 95 % de certeza | 186 | 52 | 10 |
| Primeras 100 preguntas | 94 | 1 | 5 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 268 millones de parametros en precisión completa (fp16/bf16) el modelo ocupa aproximadamente 0,5-0,6 GB de pesos; en cuantizacion Q4_K_M, alrededor de 0,2-0,3 GB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU, en telefonos modernos y en GPUs consumer como RTX 3060, RTX 4060 o superiores, ademas de A100/H100 si se busca throughput alto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y tambien en hardware movil, que es el objetivo declarado del proyecto.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados que aceptan safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Daftar Ask (FunctionGemma 270M) | 268.098.176 | no disponible | Extraccion de campos de gastos | Gemma Terms of Use | Hugging Face (safetensors + GGUF) |
| google/functiongemma-270m-it (base) | no disponible | no disponible | Function calling generico en 270M | Gemma Terms of Use | Hugging Face |
| Otros modelos de seguimiento de gastos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable claro identificado es su modelo base, que es el mismo tamano pero sin el ajuste especifico para finanzas personales ni el soporte para arabe egipcio y franco. No se han encontrado otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El ajuste se ha realizado con 14.000 preguntas inventadas; la generalizacion a consultas reales puede ser limitada, como muestran los 36 errores en la prueba de 248 preguntas.
- El modelo esta disenado para una tarea muy concreta (extraccion de campos de gasto); fuera de ese dominio su utilidad no esta documentada y el riesgo de alucinacion es alto.
- La longitud de contexto no esta documentada en la informacion disponible.
- El idioma esta limitado a arabe (con enfasis en egipcio) e ingles; no hay soporte documentado para otras lenguas.
- La licencia Gemma Terms of Use incluye restricciones de uso que deben revisarse antes de un despliegue comercial, aunque permite uso gratuito bajo sus condiciones.
- Los resultados reportados dependen de la gramatica del repositorio de Daftar; sin esa restriccion, el rendimiento puede ser peor.
- No se han publicado evaluaciones independientes ni auditorias de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedashraaff/daftar-ask-functiongemma-270m
- Repositorio de Daftar: https://github.com/AhmedAsh4/daftar
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
