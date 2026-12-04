# Miguelfer/lumin-brain

## Resumen

LUMIN Brain es un modelo publicado en Hugging Face por el usuario Miguelfer bajo el identificador `Miguelfer/lumin-brain`. No se trata de un modelo entrenado desde cero, sino de una copia no modificada del modelo `litert-community/Gemma3-1B-IT`, la version de Gemma 3 1B IT de Google convertida al formato LiteRT/MediaPipe para inferencia en dispositivo. El autor lo distribuye como parte del ecosistema LUMIN Launcher, una aplicacion que ejecuta modelos de IA de forma local en telefonos moviles sin conexion a internet, sin cuentas de usuario y sin costes de inferencia en la nube.

El modelo base es `google/gemma-3-1b-it`, un transformer decoder-only de aproximadamente 1.000 millones de parametros, ajustado con instrucciones (IT) por Google. La version publicada aqui esta cuantizada a int4 y empaquetada en un unico fichero `.task` de unos 555 MB, formato propio del runtime LiteRT/MediaPipe. El repositorio ocupa 0,6 GB en total.

Su relevancia practica es limitada como modelo de investigacion (es una redistribucion, no una aportacion tecnica nueva), pero resulta util como referencia para quien quiera desplegar Gemma 3 1B en moviles Android mediante MediaPipe LLM Inference API con pesos ya convertidos y listos para usar. La model card esta redactada en portugues y declara soporte para portugues e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), empaquetado para LiteRT/MediaPipe |
| Parametros totales | ~1.000 millones (modelo base Gemma 3 1B IT) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; el modelo base Gemma 3 1B soporta 32K tokens, pero este dato no se confirma en la ficha del autor) |
| Tipos de cuantizacion | int4 (fichero `gemma3-1b-it-int4.task`) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | `.task` (LiteRT/MediaPipe); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B IT de Google, un transformer decoder-only con atencion multi-cabeza estandar y entrenamiento por instrucciones. Esta ficha no contiene informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, mas alla de la designacion "IT" (instruction-tuned) del modelo base. No hay innovaciones tecnicas atribuibles al autor de esta publicacion: la model card indica explicitamente que es una "copia no modificada" de `litert-community/Gemma3-1B-IT`.

La aportacion del autor se limita a la redistribucion del fichero convertido a int4 en formato LiteRT/MediaPipe, optimizado para ejecucion en CPU/GPU movil mediante la MediaPipe LLM Inference API. No se documentan cambios en pesos, tokenizador ni configuracion de inferencia respecto al original.

## Capacidades

- Generacion de texto conversacional en portugues e ingles, orientada a instrucciones.
- Razonamiento basico y respuesta a preguntas de complejidad baja o media, limitado por el tamano de 1B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas breves (capacidad heredada de Gemma 3, sin garantias de calidad en tareas complejas).
- Inferencia 100% local en dispositivo, sin conexion a internet ni llamadas a API externas.
- Ejecucion mediante MediaPipe LLM Inference API en Android (y potencialmente otras plataformas compatibles con LiteRT).
- Soporte multilingue limitado a portugues e ingles segun la declaracion del autor.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en esta publicacion.

## Casos de uso

- Asistente conversacional offline en movil: integrado en LUMIN Launcher, el modelo gestiona dialogos basicos sin salir del dispositivo, lo que evita enviar datos del usuario a servidores externos.
- Prototipado rapido de aplicaciones Android con IA local: el fichero `.task` se carga directamente en MediaPipe LLM Inference API, lo que reduce el trabajo de conversion y cuantizacion previo.
- Traduccion y redaccion asistida portugues-ingles en entornos sin conectividad, como zonas rurales o desplazamientos sin cobertura.
- Procesamiento de texto sensible en local: al no requerir cuentas ni red, es adecuado para escenarios donde la politica de privacidad exige que los datos no abandonen el dispositivo.
- Educacion y demostraciones: permite mostrar el funcionamiento de un LLM en un telefono de gama media sin infraestructura de servidores, util en talleres y clases.
- Base para ajuste fino ligero o evaluacion comparativa de Gemma 3 1B en formato LiteRT frente a otras cuantizaciones (GGUF, ONNX), como referencia de rendimiento en movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~555 MB de almacenamiento para el fichero int4; en ejecucion se requiere RAM adicional para el runtime y el contexto, no cuantificada en la model card.
- GPU recomendadas: no aplica en el sentido habitual; el objetivo es ejecucion en SoC moviles (CPU/GPU integrada) mediante LiteRT/MediaPipe.
- Cabe en moviles de gama media y alta con al menos ~1-2 GB de RAM libre; no se especifican modelos concretos de dispositivo.
- Opciones de despliegue: MediaPipe LLM Inference API (Android), runtime LiteRT. No se distribuyen pesos en formatos compatibles con vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMIN Brain (esta ficha) | ~1B | no disponible | `.task` (LiteRT/MediaPipe) | Gemma Terms of Use | Hugging Face, 0 descargas |
| `litert-community/Gemma3-1B-IT` | ~1B | no disponible | `.task` (LiteRT/MediaPipe) | Gemma Terms of Use | Hugging Face (original del que deriva) |
| `google/gemma-3-1b-it` | ~1B | 32K (segun documentacion de Google, no verificada en esta ficha) | safetensors | Gemma Terms of Use | Hugging Face |

La comparativa se limita al propio linaje del modelo porque la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria. En la practica, LUMIN Brain y `litert-community/Gemma3-1B-IT` son identicos en contenido; la unica diferencia es el repositorio de publicacion.

## Limitaciones y advertencias

- No es un modelo nuevo: es una copia no modificada de `litert-community/Gemma3-1B-IT`; no aporta mejoras tecnicas ni datos de entrenamiento propios.
- El repositorio registra 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Con 1B parametros, la calidad en razonamiento complejo, matematicas y codigo es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion inherente a los LLM de este tamano, especialmente en preguntas factuales y contextos largos.
- Idiomas declarados: solo portugues e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia Gemma Terms of Use y la Gemma Prohibited Use Policy imponen restricciones de uso comercial y de finalidades; es obligatorio revisarlas antes de cualquier despliegue en produccion.
- El formato `.task` esta atado al ecosistema LiteRT/MediaPipe; no es directamente reutilizable en servidores con vLLM, TGI o llama.cpp sin conversion adicional.
- No se especifica la longitud de contexto efectiva del fichero empaquetado, lo que impide planificar casos de uso con entradas largas.
- La model card esta en portugues y no incluye informacion sobre sesgos, evaluaciones de seguridad ni limitaciones documentadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Miguelfer/lumin-brain
- Modelo original del que deriva: https://huggingface.co/litert-community/Gemma3-1B-IT
- Modelo base de Google: https://huggingface.co/google/gemma-3-1b-it
- Sitio del proyecto LUMIN: https://luminai.pt
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
