# Koliziym/MimiAI

## Resumen

MimiAI es un modelo de lenguaje compacto publicado por el usuario Koliziym en Hugging Face, orientado exclusivamente al idioma ruso y distribuido en formato GGUF para su ejecución mediante llama.cpp y runtimes compatibles. Con aproximadamente 109,5 millones de parámetros totales y un repositorio de solo 0,4 GB, se posiciona como una herramienta de muy bajo coste computacional pensada para pruebas locales rápidas, validación de pipelines y depuración de comportamiento conversacional, no para producción.

La model card describe el modelo como experimental y de propósito de test, con un estilo de respuestas "anidado o multinivel" (вложенный / многоуровневый) y un entorno de desarrollo declarado de PC local con GPU de 8 GB de VRAM. No se documentan detalles sobre arquitectura interna, dataset de entrenamiento, proceso de alineación ni resultados de evaluación, lo que limita seriamente cualquier valoración técnica de su calidad.

Su relevancia es marginal dentro del ecosistema: se trata de un artefacto de pruebas personales con licencia Apache 2.0, sin benchmarks publicados y con un volumen de descargas muy reducido. Resulta útil únicamente como banco de pruebas para integrar modelos GGUF en flujos de llama.cpp o para experimentar con plantillas de diálogo en ruso sobre hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no documentada en la model card) |
| Parametros totales | 109.529.856 (~109,5 M) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos GGUF; no se detallan variantes) |
| Idiomas soportados | ruso (ru) exclusivamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y runtimes compatibles) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo: la model card no especifica si se trata de un transformer decoder-only, un modelo tipo GPT pequeno, una destilacion o un fine-tuning sobre una base existente. El unico dato estructural fiable es el recuento de parametros del Hub (109.529.856), coherente con un modelo de escala muy reducida, probablemente por debajo de los 200 M de parametros.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF, DPO o SFT, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card menciona un caracter de respuestas "anidado / multinivel", pero sin especificar el mecanismo que lo produce ni si deriva de un formato de prompt concreto. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa.

## Capacidades

- Generacion de texto conversacional en ruso, con un estilo descrito por el autor como de estructura anidada o multinivel.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ruso; no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Uso previsto por el autor: pruebas rapidas, verificacion de pipelines y depuracion de plantillas de dialogo.

## Casos de uso

- Pruebas de integracion de llama.cpp: sirve para validar la carga de pesos GGUF, la tokenizacion y el bucle de generacion en un entorno de desarrollo antes de desplegar modelos mayores, gracias a su tamano de 0,4 GB.
- Depuracion de plantillas de chat en ruso: permite comprobar como responde un modelo pequeno ante distintos formatos de prompt y system prompt sin consumir recursos de GPU dedicada.
- Banco de pruebas de latencia en hardware modesto: con 109 M de parametros cabe en GPUs de 8 GB o incluso en CPU, lo que facilita medir tiempos de respuesta en escenarios de borde.
- Validacion de pipelines de evaluacion automatizada: util como modelo "dummy" para verificar que un harness de benchmarks o un sistema de logging funciona correctamente antes de ejecutar modelos reales.
- Experimentacion con salidas multinivel: para quienes quieran estudiar el formato de respuesta anidada que menciona el autor en tareas de estructuración de texto.
- Docencia y demostraciones: ejemplo minimo de modelo conversacional en ruso para explicar el ciclo completo de inferencia con GGUF en talleres o clases.
- Pruebas de robustez de filtros y guardrails: al ser un modelo de baja calidad esperada, permite comprobar que los sistemas de moderacion detectan salidas incoherentes o alucinadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion de 4 bits; el repo completo ocupa 0,4 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor declara pruebas en una GPU de 8 GB. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en Raspberry Pi o telefonos con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), y runtimes compatibles con el formato; el tag endpoints_compatible sugiere compatibilidad con la API de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano, se espera generacion en tiempo real o superior en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|---|
| MimiAI (Koliziym) | ~109,5 M | no disponible | ru | Apache 2.0 | GGUF | no disponibles |
| Qwen2.5-0.5B | ~494 M | 32.768 tokens | multilingue (incluye ru) | Apache 2.0 | safetensors, GGUF | publicados por el autor |
| SmolLM2-135M | ~135 M | 8.192 tokens | principalmente ingles | Apache 2.0 | safetensors, GGUF | publicados por el autor |
| TinyLlama-1.1B | ~1,1 B | 2.048 tokens | ingles (con ruso limitado) | Apache 2.0 | safetensors, GGUF | publicados por el autor |

La comparativa es orientativa: MimiAI no publica evaluaciones, por lo que no puede establecerse una comparacion de rendimiento rigurosa con estas alternativas, que si documentan arquitectura, contexto y resultados.

## Limitaciones y advertencias

- Modelo declarado explicitamente como experimental y de pruebas: el autor advierte de que no debe usarse para tareas criticas, datos facticos ni produccion sin verificacion adicional.
- Riesgo elevado de alucinacion y de respuestas incoherentes por su escala (~109 M de parametros) y la ausencia de documentacion sobre alineacion.
- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos en ruso, puede reflejar sesgos culturales y linguisticos de esa procedencia.
- Limitacion idiomatica: solo ruso; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Contexto maximo desconocido: no se puede planificar su uso en conversaciones largas sin pruebas previas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor desaconseja el uso en produccion; la licencia no garantiza calidad ni exactitud.
- Ausencia total de benchmarks, ficha de modelo detallada y datos de entrenamiento: dificulta cualquier auditoria tecnica o evaluacion de riesgos.
- El nombre del autor aparece de forma inconsistente en la model card ("koliziym" frente a "Koliziym" en el Hub), lo que sugiere un artefacto de publicacion informal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Koliziym/MimiAI
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
