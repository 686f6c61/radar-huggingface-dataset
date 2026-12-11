# JoaoK90/token_Explorer

## Resumen

Token Explorer (publicado en Hugging Face como `JoaoK90/token_Explorer`, con el título "Text Explorer" en su model card) no es un modelo de lenguaje en sentido estricto, sino un Space de Gradio concebido como demo docente universitaria. Su propósito es abrir la "caja negra" de un LLM y mostrar, paso a paso, cómo se genera texto token a token y cómo se aplica la marca de agua SynthID Text de Google DeepMind sobre esa generación. El repositorio expone el flujo completo: tokenización, paso por el Transformer, cálculo de probabilidades, top-k, bits con clave, torneo de muestreo, anexado del token y detección posterior con la clave.

El autor, JoaoK90, no entrena ningún modelo propio: el Space descarga y sirve checkpoints externos configurables mediante la variable de entorno `EXPLORER_MODELS`, cuyo valor por defecto es Gemma 2 (`google/gemma-2-9b`). Por tanto, la generación de texto corre a cargo de Gemma 2, sujeto a los Gemma Terms of Use, mientras que la capa de marca de agua se apoya en la implementación de referencia de SynthID Text (Apache 2.0), con correcciones de compatibilidad propias y un script `scripts/prompt_demo.py`.

Su relevancia es fundamentalmente pedagógica y de investigación sobre procedencia de contenido: permite inspeccionar la distribución de probabilidad en cada paso y entender cómo un esquema de watermarking con clave modifica el muestreo. No debe confundirse con un modelo listo para producción: la model card advierte explícitamente que es una demo docente, no un producto de Google y que no está respaldada por Google ni por Google DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio; demo Gradio que sirve checkpoints externos (por defecto Gemma 2, `google/gemma-2-9b`) e integra SynthID Text |
| Parametros totales | Depende del checkpoint configurado en `EXPLORER_MODELS`; por defecto Gemma 2 de 9B (dato del checkpoint, no del Space) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (el Space); Gemma 2 se rige por Gemma Terms of Use |
| Formato de pesos | No disponible (checkpoints descargados desde Hugging Face en tiempo de ejecución) |

## Arquitectura y entrenamiento

El Space no entrena ningún modelo. Su arquitectura es una aplicación Gradio (`app.py`, SDK 6.17.3, Python 3.10) que orquesta dos componentes: por un lado, la inferencia de un LLM externo configurable mediante `EXPLORER_MODELS` (lista separada por comas de checkpoints a descargar; por defecto Gemma 2 9B, que requiere aceptar la licencia y proporcionar `HF_TOKEN` como secreto); por otro, la implementación de referencia de SynthID Text de Google DeepMind, incluida en `synthid_text_repo/` con correcciones de compatibilidad del proyecto y un script de demostración `scripts/prompt_demo.py`.

La innovación técnica que se ilustra es el esquema de watermarking de SynthID Text: en cada paso de generación se calculan los bits con clave (keyed bits), se ejecuta un torneo de muestreo sobre las probabilidades top-k y se selecciona el token, que se anexa a la secuencia. La detección posterior se realiza con la misma clave, produciendo una puntuación estadística. El Space funciona sobre ZeroGPU y también en CPU. No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, ya que el autor no entrena modelos.

## Capacidades

- Visualización paso a paso de la generación de texto: tokenización, paso por el Transformer, distribución de probabilidades, filtrado top-k, muestreo y anexado del token.
- Aplicación y visualización del watermarking SynthID Text sobre la generación, incluyendo los bits con clave y el torneo de muestreo.
- Detección de la marca de agua con la clave correspondiente, devolviendo una puntuación estadística.
- Configuración de múltiples checkpoints mediante `EXPLORER_MODELS` para comparar comportamiento entre modelos.
- Modo `EXPLORER_LLM_ONLY=1` que oculta toda la funcionalidad de watermark y deja solo la exploración del LLM.
- Ejecución en ZeroGPU y en CPU.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Docencia universitaria sobre funcionamiento interno de los LLM: el Space permite recorrer la generación token a token y mostrar en clase cómo se forma la distribución de probabilidad y cómo actúa el filtrado top-k.
- Formación sobre watermarking de contenido generado: ilustra con las claves públicas de demostración cómo SynthID Text modifica el muestreo y cómo se detecta después con la clave.
- Investigación y prototipado de esquemas de procedencia: sirve como banco de pruebas para experimentar con la implementación de referencia de SynthID Text y sus correcciones de compatibilidad.
- Comparación cualitativa de checkpoints: al configurar `EXPLORER_MODELS` con varios modelos, permite contrastar en la interfaz cómo cambian las distribuciones y el efecto del watermark entre ellos.
- Demostraciones de transparencia algorítmica: útil en charlas y talleres para explicar por qué una puntuación de detección es una estadística bruta y no una probabilidad calibrada.
- Formación de equipos de producto sobre límites de la detección de IA: el propio disclaimer de la demo sirve para enseñar que este esquema no puede determinar si un texto arbitrario fue escrito por una IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el Space; depende del checkpoint configurado. Con el valor por defecto (Gemma 2 9B) se requiere hardware de GPU de gama alta, aunque la demo está pensada para ejecutarse en ZeroGPU.
- GPU recomendadas: no disponible. ZeroGPU de Hugging Face es el entorno previsto; también funciona en CPU.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: Space de Gradio en Hugging Face (ZeroGPU o CPU). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelo subyacente | Watermark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Token Explorer (JoaoK90) | Demo docente Gradio | Configurable; por defecto Gemma 2 9B | SynthID Text (claves públicas de demo) | Apache 2.0 (Space) | Hugging Face Space |
| SynthID Text (Google DeepMind) | Implementación de referencia | No incluye modelo | SynthID Text | Apache 2.0 | GitHub |
| Gemma 2 (`google/gemma-2-9b`) | Modelo de lenguaje | Propio | No incluido | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: es una demo docente; no debe evaluarse como un LLM listo para producción.
- Las claves de watermark en `synthid_text_repo/keys/` son públicas y de demostración; no sirven para proteger contenido real.
- Las puntuaciones de detección son estadísticas brutas, no probabilidades, y no hay umbral de decisión calibrado; la demo no puede determinar si un texto arbitrario fue escrito por una IA.
- El texto generado no se revisa y puede ser erróneo, sesgado u ofensivo; no constituye asesoramiento de ningún tipo.
- Si se configura Gemma, su uso queda sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; Gemma es un modelo con acceso restringido que exige aceptar la licencia y un token de lectura (`HF_TOKEN`).
- La demo no está respaldada por Google ni por Google DeepMind.
- Se desaconseja introducir información personal o confidencial en los prompts o en los textos a puntuar.
- No se documentan idiomas soportados, contexto máximo ni cuantizaciones; estos datos dependen del checkpoint configurado y no están disponibles en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción mínima y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoK90/token_Explorer
- SynthID Text (Google DeepMind, implementación de referencia): https://github.com/google-deepmind/synthid-text
- Fork del proyecto con correcciones: https://github.com/JoaoK90/synthid-text/tree/contentProtection
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Checkpoint por defecto (Gemma 2 9B): https://huggingface.co/google/gemma-2-9b
