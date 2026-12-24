# atharvamjx/Mystery-llm

## Resumen

Mystery-llm es un modelo de lenguaje de generacion de texto ajustado para conversacion (chat) publicado en Hugging Face por el usuario atharvamjx, con fecha de creacion del 23 de diciembre de 2026. La model card lo describe como un "modelo anonimo para un reto de evaluacion de LLM", cuya finalidad es que otros usuarios averiguen que hace bien, donde falla y hasta que punto es fiable. Se trata por tanto de un artefacto de evaluacion y no de un modelo documentado de produccion.

Los metadatos del Hub indican que la arquitectura pertenece a la familia OLMo 3 (etiqueta `olmo3` de transformers) y que los pesos completos suman 7.298.011.136 parametros, es decir, un modelo de clase 7B con pesos en formato safetensors y un tamano de repositorio de 14,6 GB, coherente con pesos en precision de 16 bits. El pipeline declarado es `text-generation`, el idioma soportado es exclusivamente ingles y la licencia es Apache 2.0.

Su relevancia es acotada pero clara: sirve como ejercicio de caracterizacion de un modelo opaco, ya que el autor no publica detalles de entrenamiento, contexto, datos ni resultados de benchmarks. Cualquier evaluacion debe hacerse empiricamente, cargando el modelo y probandolo, tal y como propone la propia model card con un ejemplo de carga en 4 bits mediante bitsandbytes en una GPU T4 de Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo OLMo 3 (etiqueta `olmo3` en transformers); detalles internos no disponibles |
| Parametros totales | 7.298.011.136 (clase 7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el ejemplo de carga usa 4 bits NF4 con bitsandbytes (configuracion recomendada por el autor, no una lista oficial de cuantizaciones publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion disponible sobre la arquitectura es la etiqueta `olmo3` incluida en los metadatos de Hugging Face, que vincula el modelo a la familia OLMo 3 de Ai2, junto con el pipeline `text-generation` y el tag `conversational`, que indican que se trata de un modelo ajustado para instrucciones y conversacion. Los metadatos del Hub confirman 7.298.011.136 parametros totales y un repositorio de 14,6 GB en safetensors.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card no incluye ningun apartado de entrenamiento; unicamente describe la finalidad del modelo (reto de evaluacion) y las instrucciones de carga en un entorno de Colab con GPU T4.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno, segun el pipeline `text-generation` y el tag `conversational`.
- Ajuste para instrucciones (instruction-tuned), segun la propia model card.
- Capacidad de razonamiento, codigo o matematicas: no documentada en la informacion disponible; debe verificarse empiricamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` presente en el Hub.

## Casos de uso

- Caracterizacion y evaluacion de modelos: el proposito declarado es un reto de evaluacion; un equipo de investigacion puede someterlo a baterias de prompts para identificar fortalezas, fallos y riesgos de fiabilidad antes de considerarlo en otro contexto.
- Pruebas de pipelines de transformers y bitsandbytes: el snippet de la model card permite validar rapidamente una carga en 4 bits NF4 en una GPU T4 sin necesidad de descargar pesos no cuantizados adicionales.
- Generacion de texto en ingles en prototipos internos: con licencia Apache 2.0, puede integrarse en demos de chat para validar interfaces conversacionales sin compromiso de produccion.
- Evaluacion comparativa de seguridad y alucinacion: al no estar alineado ni documentado su entrenamiento, es util como sujeto de pruebas en estudios sobre robustez y sesgos en modelos de 7B.
- Experimentos academicos de ingenieria de prompts: el autor pide reportar el prompt de sistema y los ajustes de generacion, lo que lo convierte en una tarea reproducible para estudiantes.
- Educacion sobre cuantizacion: sirve como ejemplo practico de carga de un modelo de 7B en 4 bits para explicar el compromiso entre precision, VRAM y calidad.
- Baseline en competiciones y retos de LLM: al ser anonimo y de reciente publicacion, puede actuar como modelo de referencia en pruebas de deteccion de capacidades ocultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 14,6 GB solo de pesos, mas espacio para la cache KV; necesitaria del orden de 16-18 GB segun la longitud de contexto (calculo orientativo, no facilitado por el autor).
- VRAM estimada con cuantizacion de 4 bits NF4: alrededor de 4-5 GB de pesos mas cache KV, lo que permite cargarlo en una T4 de 16 GB como sugiere la model card.
- GPU recomendadas: el autor menciona explicitamente una T4 de Colab o superior. Por tamano, encaja en tarjetas de 16 GB o mas; no hay datos especificos para A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? Con cuantizacion de 4 bits es probable que quepa en tarjetas de 8 GB o superiores (no confirmado por el autor); en 16 bits requeriria tarjetas de 24 GB como una RTX 4090.
- Opciones de despliegue: transformers con bitsandbytes, segun el ejemplo oficial. No se documentan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mystery-llm | 7,3B | no disponible | Apache 2.0 | Hugging Face (atharvamjx/Mystery-llm) | Modelo anonimo de reto de evaluacion; sin benchmarks ni datos de entrenamiento publicados |
| OLMo 3 7B (Ai2) | ~7B | no disponible en esta ficha | Apache 2.0 (familia OLMo) | Hugging Face / Ai2 | Familia de referencia sugerida por la etiqueta `olmo3`; documentacion publica extensa |
| Llama 3.1 8B Instruct | ~8B | 128K (segun documentacion publica de Meta) | Llama Community License | Hugging Face | Alternativa de tamano similar con amplia documentacion de contexto y benchmarks |

No disponible comparativa de rendimiento: no existen datos de benchmarks para Mystery-llm en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo anonimo de reto, no se conoce su procedencia real ni el dataset de entrenamiento; el origen "Shared after the event" sugiere que se publica tras un evento de evaluacion.
- Sesgos: no documentados; un modelo en ingles entrenado sin informacion de alineacion puede reproducir sesgos culturales y linguisticos propios del corpus de entrenamiento.
- Riesgo de alucinacion: elevado en principio al no haber documentacion de alineacion ni de datos de verificacion; debe medirse empiricamente.
- Limitacion de idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto desconocida: cualquier uso con documentos largos requiere verificar el limite real del modelo.
- Licencia Apache 2.0 permite uso comercial y modificacion con atribucion, pero no se ofrecen garantias del autor sore la calidad del modelo (verificar el texto completo de la licencia en el enlace oficial).
- No apto para produccion sin evaluacion previa: la model card pide reportar prompt de sistema y ajustes de generacion, lo que indica que el comportamiento depende fuertemente de la configuracion.
- El ejemplo de carga utiliza el token de Hugging Face en Colab Secrets; no se recomienda exponerlo en notebooks compartidos.
- Etiquetas think: la model card no las menciona; si el modelo las usase en algun momento, no hay informacion disponible al respecto.
- Descargas y likes en el Hub son 0 en la fecha consultada, lo que indica que todavia no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atharvamjx/Mystery-llm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
