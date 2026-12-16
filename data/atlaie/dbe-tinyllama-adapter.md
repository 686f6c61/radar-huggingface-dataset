# atlaie/dbe-tinyllama-adapter

## Resumen

`atlaie/dbe-tinyllama-adapter` no es un modelo en sentido estricto, sino una entrada de demostracion de una evaluacion a doble ciego (double-blind evaluation) sobre un benchmark sustituto de biologia. El repositorio contiene unicamente una model card y no aloja pesos ni ficheros de adaptador: describe como se combina el modelo base `TinyLlama/TinyLlama-1.1B-Chat-v1.0` (1.100 millones de parametros, arquitectura transformer decoder-only) con un adaptador LoRA publico de terceros, `zjudai/flowertune-general-nlp-lora-tinyllama-1.1b-chat-v1.0`, que actua como sustituto de un adaptador privado.

El objetivo del proyecto es demostrar un flujo de evaluacion verificable: el propietario del benchmark lanza un job, el propietario del modelo comparte el adaptador con un enclave, y el resultado queda registrado con hashes SHA-256 y una entrada en el log de transparencia Rekor de Sigstore. La relevancia es metodologica (trazabilidad y evaluacion de terceros), no de rendimiento del modelo.

El adaptador se ejecuta en el job en precision float32 sobre 2 hilos de CPU, lo que da una idea de la escala modesta del montaje. Los resultados se publican en el dataset `atlaie/dbe-bio-standin-results` bajo la entrada `tinyllama-dbe-adapter`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base TinyLlama-1.1B-Chat) con adaptador LoRA |
| Parametros totales | 1.100 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base TinyLlama declara 2048 tokens, no confirmado aqui) |
| Tipos de cuantizacion | No disponible; el job usa float32 |
| Idiomas soportados | No disponibles |
| Licencia | `other` en el campo del repo; el texto de la card es CC-BY-4.0; el adaptador de origen no declara licencia; el modelo base es Apache-2.0 |
| Formato de pesos | No se redistribuyen pesos en este repo; el adaptador de origen usa `adapter_model.safetensors` y `adapter_config.json` |

## Arquitectura y entrenamiento

El modelo base es TinyLlama-1.1B-Chat, un transformer decoder-only de 1.100 millones de parametros derivado de la familia Llama, afinado para chat. Sobre el se aplica un adaptador LoRA (`dbe_adapter`) procedente del repositorio `zjudai/flowertune-general-nlp-lora-tinyllama-1.1b-chat-v1.0`, en la revision `fe3854b53ddf9870047f1eda04ea927c42f1644b`. No se proporciona informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens, ni si hubo RLHF o DPO.

La innovacion tecnica del montaje no esta en el modelo sino en el procedimiento de evaluacion: se fija la revision del modelo base (`fe8a4ea1ffedaf415f4da2f062534de366a451e6`) y se verifica su integridad con un hash `dirhash-sha256/1` (`d1e29a1ad2ef057d7d4ebfe3c435a43e015d8b202c8ace1719a5b1eb5b17eb15`), y se hace lo propio con el adaptador (`c2dd29137d2c71bcd402ec0bb875fb3f855c04b1387e5833307245c132b61cce`). El job se ejecuta en un enclave y el recibo de ejecucion se ancla en Rekor (logIndex 4403576834).

## Capacidades

- Generacion de texto conversacional heredada de TinyLlama-1.1B-Chat.
- Responder preguntas de opcion multiple de nivel de libro de texto en el benchmark sustituto de biologia `atlaie/dbe-bio-standin`.
- Capacidad de servir como sujeto de evaluacion a doble ciego con trazabilidad criptografica.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Demostracion de evaluacion a doble ciego: el repositorio sirve como entrada de ejemplo para mostrar como un propietario de benchmark y un propietario de modelo pueden colaborar sin revelar el adaptador privado, usando un adaptador publico como sustituto verificable por hash.
- Auditoria de procedencia de modelos: permite comprobar que un job concreto uso exactamente una revision del modelo base y un adaptador determinados, gracias a los hashes `dirhash-sha256/1` y al recibo anclado en Rekor.
- Verificacion de recibos de evaluacion: con `verify_all.py` del repositorio de codigo se pueden reproducir las comprobaciones de integridad de los recibos y de los repositorios publicados.
- Pruebas de infraestructura de enclaves: al ejecutarse en float32 con 2 hilos de CPU, el montaje sirve para validar pipelines de evaluacion en entornos aislados de baja capacidad.
- Docencia y formacion en evaluacion reproducible: el caso ilustra buenas practicas de fijado de revisiones, hashes de directorios y registro publico de resultados.
- Referencia para diseno de benchmarks sustitutos: el benchmark de biologia de nivel de libro de texto con cuatro opciones sirve como plantilla para construir evaluaciones que no expongan datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card remite al dataset `atlaie/dbe-bio-standin-results` (entrada `tinyllama-dbe-adapter`) para consultar la puntuacion obtenida en el benchmark sustituto de biologia, pero no incluye la cifra en el texto proporcionado. La propia card advierte que la puntuacion no dice nada sobre ningun riesgo biologico real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de 1.100 millones de parametros en float32 se necesitarian del orden de 4,4 GB solo para pesos, pero este dato no aparece en la card.
- GPU recomendadas: no disponibles; el job descrito se ejecuta en CPU con 2 hilos y precision float32.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni ficheros de adaptador; solo una model card. No es directamente desplegable.
- El adaptador de origen (`zjudai/flowertune-general-nlp-lora-tinyllama-1.1b-chat-v1.0`) no declara licencia, lo que impide asumir permisos de uso comercial sobre el adaptador.
- El campo de licencia del repo es `other` porque el adaptador no es del autor; el texto de la card es CC-BY-4.0 y el modelo base es Apache-2.0.
- La evaluacion es de terceros: ningun desarrollador del modelo base ni del adaptador participo en ella.
- El benchmark es un sustituto de nivel de libro de texto; sus puntuaciones no deben interpretarse como medida de capacidad real en biologia ni de riesgo.
- La card remite a `LIMITS.md` en el repositorio de resultados, que enumera cuatro limitaciones aplicables a todos los recibos y puntuaciones del demo; su contenido no se detalla en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, aunque son inherentes a un modelo de 1.100 millones de parametros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/atlaie/dbe-tinyllama-adapter
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Adaptador de origen: https://huggingface.co/zjudai/flowertune-general-nlp-lora-tinyllama-1.1b-chat-v1.0
- Dataset del benchmark: https://huggingface.co/datasets/atlaie/dbe-bio-standin
- Resultados: https://huggingface.co/datasets/atlaie/dbe-bio-standin-results
- Limitaciones del demo: https://huggingface.co/datasets/atlaie/dbe-bio-standin-results/blob/main/LIMITS.md
- Repositorio de codigo y verificacion: https://github.com/atlaie/dbe-hf-demo
- Entrada en Rekor: https://search.sigstore.dev/?logIndex=4403576834
- Registro OpenClaims: https://openclaims.global/#/record/b4971642c1be8a20d003bb9f18c6a1560dbab9df7556760225691a783a2ec64f
