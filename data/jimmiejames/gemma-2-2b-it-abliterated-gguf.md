# Jimmiejames/gemma-2-2b-it-abliterated-GGUF

## Resumen
Repositorio de cuantizaciones GGUF del modelo Gemma-2 2B IT abliterado, publicado por el usuario Jimmiejames como espejo del trabajo de Bartowski. Se trata de un fine-tune del modelo google/gemma-2-2b-it al que se le ha aplicado la tecnica de "abliteration", que elimina selectivamente las direcciones de activacion asociadas al rechazo para reducir las negativas del modelo. El resultado es un modelo conversacional de 2,6 mil millones de parametros con un comportamiento menos restrictivo que el original.

El repositorio contiene unicamente un archivo GGUF cuantizado en Q4_K_M (segun la model card), pensado para su uso directo en motores de inferencia locales como llama.cpp u Ollama. El modelo hereda la arquitectura y el conocimiento del Gemma-2 2B IT de Google, incluido su contexto nativo de 8K tokens, pero no se ha publicado ninguna ficha detallada sobre el proceso de abliteracion ni sobre los datos utilizados en el fine-tune.

Su relevancia practica radica en ofrecer una alternativa de bajo consumo de memoria (apta para hardware consumer) que responde sin filtros de rechazo excesivos, algo util para experimentacion en investigacion de alineamiento o para tareas en las que el modelo original rechaza peticiones legitimas. La licencia Gemma impone condiciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en google/gemma-2-2b-it) |
| Parametros totales | 2.614.341.888 (2,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en esta ficha; el base google/gemma-2-2b-it declara 8.192 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base google/gemma-2-2b-it es un transformer decoder-only denso de aproximadamente 2,6 mil millones de parametros, entrenado por Google con datos propios y afinado por instrucciones. Sobre ese checkpoint se ha aplicado un proceso de abliteration: una tecnica que identifica la direccion del espacio de activaciones responsable del comportamiento de rechazo y ortogonaliza los pesos frente a ella, consiguiendo que el modelo deje de emitir negativas predefinidas.

La model card del repositorio no documenta el metodo exacto de abliteration, los datos de fine-tune, el numero de tokens empleados ni si se aplico RLHF o DPO adicional. El GGUF fue generado por Bartowski (con imatrix, segun los tags) y Jimmiejames lo republica como espejo sin modificar los pesos. El unico archivo incluido es la cuantizacion Q4_K_M.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento y tareas de comprension del lenguaje.
- Generacion y explicacion de codigo, en la medida en que lo soporte el checkpoint base.
- Resolucion de problemas matematicos basicos.
- Reduccion del comportamiento de rechazo frente al Gemma-2 2B IT original, gracias a la abliteration.
- Capacidad de ejecucion local en hardware modesto mediante llama.cpp, Ollama u otros motores GGUF.
- Idiomas: no disponibles (el base Gemma-2 soporta multiples idiomas, pero esta ficha no aporta lista concreta).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio o capacidades multimodales: no disponibles.

## Casos de uso
- Experimentacion en investigacion de alineamiento: el modelo permite estudiar comparativamente el efecto de la abliteration sobre las activaciones y las respuestas, ejecutando prompts que el Gemma-2 IT rechazaria y analizando la diferencia.
- Demos conversacionales en local: al caber en GPUs consumer con cuantizacion Q4_K_M, es adecuado para prototipos de chatbot en portatiles o estaciones de trabajo sin GPU dedicada de gama alta.
- Generacion de texto creativo sin friccion excesiva en tematicas sensibles: util en contextos editoriales o academicos en los que las negativas del modelo base resultan un obstaculo.
- Evaluacion de cuantizaciones: al existir un GGUF Q4_K_M publicado, sirve como banco de pruebas para medir degradacion de calidad frente a pesos completos o cuantizaciones superiores.
- Enseñanza de despliegue de modelos abiertos: permite ilustrar el flujo completo de carga de GGUF con llama.cpp u Ollama, con requisitos de memoria modestos.
- Aplicaciones de bajo presupuesto on-device: asistentes simples en hardware con 4-8 GB de VRAM o CPU, donde un modelo de 2,6 B cuantizado ofrece tiempos de respuesta razonables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con Q4_K_M, en torno a 1,8-2,2 GB de memoria para los pesos mas overhead de contexto; los calculos son aproximados a partir del tamano del modelo y no de mediciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX A2000), e incluso integradas con memoria compartida; en A100/H100 obviamente cabe pero el modelo es demasiado pequeño para aprovecharlas.
- Cabe en GPU consumer: si, ampliamente, en RTX 3060 o superiores y en la mayoria de portatiles con GPU dedicada.
- Despliegue: llama.cpp, Ollama, LM Studio, y otros motores que soporten GGUF; compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles; para un 2,6 B Q4_K_M en GPU consumer se puede esperar del orden de decenas de tokens por segundo, pero no hay datos publicados en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jimmiejames/gemma-2-2b-it-abliterated-GGUF | 2,6 B | No disponible (base: 8K) | Gemma Terms | GGUF Q4_K_M | Espejo de Bartowski, abliterado |
| bartowski/gemma-2-2b-it-abliterated-GGUF | 2,6 B | No disponible (base: 8K) | Gemma Terms | GGUF (multiples cuantizaciones) | Repositorio original |
| google/gemma-2-2b-it | 2,6 B | 8.192 tokens | Gemma Terms | safetensors | Checkpoint oficial de Google |
| Llama-3.2-1B-Instruct | 1,2 B | 128K tokens | Llama 3.2 Community | safetensors/GGUF | Alternativa mas ligera de Meta |

La principal diferencia entre este repositorio y el de Bartowski es que aqui solo se incluye el fichero Q4_K_M, mientras que el original ofrece varias cuantizaciones. Frente a google/gemma-2-2b-it, la diferencia clave es el comportamiento abliterado, a costa de perder alineamiento y seguridad.

## Limitaciones y advertencias
- La abliteration elimina barreras de seguridad: el modelo puede generar contenido que el Gemma-2 IT original rechazaria, con implicaciones legales y eticas si se usa en produccion.
- Riesgo de alucinacion: como cualquier modelo de 2,6 B, tiende a inventar datos, especialmente en tareas factuales o matematicas complejas.
- La model card no documenta el proceso de abliteration ni los datos de fine-tune, por lo que no se puede auditar su comportamiento sesgado.
- Contexto: aunque el base soporta 8K tokens, la ficha del espejo no lo confirma explicitamente; usar ventanas largas requiere verificar con el checkpoint original.
- Licencia Gemma Terms of Use: impone condiciones de uso comercial (atribucion, redistribucion bajo los mismos terminos y politicas de uso prohibido) que deben revisarse antes de desplegar en producto.
- Idiomas: no hay lista oficial en el repo; si se requiere soporte multilingue verificar con pruebas propias.
- Es un mirror sin modificaciones: la responsabilidad de calidad de la cuantizacion Q4_K_M recae en Bartowski.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de comunidad que valide su calidad.

## Enlaces
- [Hugging Face: Jimmiejames/gemma-2-2b-it-abliterated-GGUF](https://huggingface.co/Jimmiejames/gemma-2-2b-it-abliterated-GGUF)
- [Repositorio original de Bartowski](https://huggingface.co/bartowski/gemma-2-2b-it-abliterated-GGUF)
- [Modelo base google/gemma-2-2b-it](https://huggingface.co/google/gemma-2-2b-it)
