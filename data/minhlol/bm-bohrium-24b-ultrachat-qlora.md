# minhlol/Bm-bohrium-24B-UltraChat-QLoRA

## Resumen

Bm-bohrium-24B-UltraChat-QLoRA es un adaptador PEFT (QLoRA) publicado por el usuario minhlol sobre su propio checkpoint minhlol/Bm-bohrium-7B-continued-QLoRA. Segun la model card, el autor ha extendido un backbone de aproximadamente 24.001.085.184 parametros (495 capas de lenguaje mas un ViT y un projector) y ha entrenado un adaptador para tareas de vision-lenguaje. El modelo se declara explicitamente como experimental y como prototipo, sin pretraining completo a escala de 24B.

El problema que aborda es la experimentacion de bajo coste con adaptacion multimodal sobre un backbone congelado en NF4. El entrenamiento de vision cubre 623 actualizaciones y 226.776 tokens de respuesta, con una mezcla de datos del 20% imagenes en vietnamita, 20% imagenes en ingles, 30% UltraChat y 30% vi-alpaca. Se entrenaron el encoder ViT, el projector y el adaptador de lenguaje, manteniendo el backbone cuantizado fijo.

Su relevancia actual es limitada y de caracter exploratorio: cero descargas, dos likes, licencia no declarada y ausencia de benchmarks publicos. Resulta util como referencia tecnica para quien quiera reproducir un pipeline QLoRA multimodal con backbone NF4, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje con encoder ViT y projector (vision-lenguaje), adaptador QLoRA sobre backbone NF4 |
| Parametros totales | 24.001.085.184 (backbone de 495 capas de lenguaje mas ViT/projector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone en NF4; adaptador y vision en safetensors; no hay GGUF |
| Idiomas soportados | en, vi |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter/, vision.safetensors, projector.safetensors, backbone NF4 en language/) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de lenguaje de 24B congelado en cuantizacion NF4, un encoder ViT, un projector y un adaptador de lenguaje entrenable. El autor indica que el modelo deriva de un checkpoint de 7B expandido, y advierte que no ha recibido pretraining completo a la escala de 24B, por lo que la calidad del backbone a ese tamano no esta garantizada. El repo ocupa 42,2 GB e incluye el backbone NF4, el adaptador, los pesos de vision y el estado necesario para continuar el entrenamiento.

El entrenamiento de vision consistio en 623 actualizaciones y 226.776 tokens de respuesta. Se entrenaron el encoder ViT, el projector y el adaptador de lenguaje, mientras el backbone NF4 permanecio fijo. La mezcla de datos fue 20% imagenes en vietnamita, 20% imagenes en ingles, 30% UltraChat y 30% vi-alpaca. El autor afirma haber verificado gradientes y cambios reales de pesos en encoder y projector, y remite a vision_validation.json para una evaluacion held-out pequena antes y despues del entrenamiento, sin que constituya un benchmark amplio. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y vietnamita, heredada del backbone y del adaptador.
- Descripcion y respuesta a preguntas sobre imagenes, mediante el encoder ViT y el projector entrenados.
- Instrucciones multimodales basicas: el ejemplo de la model card pide describir una imagen en vietnamita.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a en y vi; no se declara castellano.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Vision: si, como prototipo experimental sin garantias de precision.

## Casos de uso

- Investigacion de pipelines QLoRA multimodales: el repo incluye el estado de entrenamiento y los pesos de vision, lo que permite reanudar el ajuste y estudiar el efecto de entrenar ViT y projector sobre un backbone NF4 congelado.
- Prototipado de descripcion de imagenes en vietnamita: el modelo puede recibir una imagen y una instruccion de texto y devolver una descripcion, util para validar el flujo de carga con load_bm24_vision.py antes de invertir en un modelo mayor.
- Evaluacion de tecnicas de cuantizacion: al mantener el backbone en NF4 y entrenar solo adaptadores, sirve para medir la degradacion de calidad frente a un ajuste completo en tareas de vision-lenguaje.
- Generacion de respuestas conversacionales bilingues en entornos de prueba: con la mezcla UltraChat y vi-alpaca, puede emplearse para comparar respuestas en ingles y vietnamita en un entorno controlado.
- Docencia y experimentacion academica: su tamano de repo (42,2 GB) y su naturaleza experimental lo hacen adecuado para practicas de carga de adaptadores PEFT y pesos de vision en laboratorio.
- Base para futuros ajustes: al incluir el estado para continuar el entrenamiento, puede servir como punto de partida para quien quiera anadir datos propios de vision en vietnamita o ingles.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de CI/CD, dado que no hay benchmarks ni garantias de calidad declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona vision_validation.json, una evaluacion held-out pequena antes y despues del entrenamiento, que el propio autor califica como no equivalente a un benchmark amplio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 42,2 GB; con backbone en NF4 se requiere al menos una GPU con 48 GB para cargar backbone, adaptador, ViT y projector con margen, aunque la cifra exacta no esta documentada.
- GPU recomendadas: A100 80 GB o H100 para carga holgada; A100 40 GB o L40S 48 GB como minimo practico.
- Cabe en GPU de consumo: no de forma completa; una RTX 4090 de 24 GB no permite cargar el conjunto tal como se distribuye.
- Opciones de despliegue: carga mediante la libreria peft y el script load_bm24_vision.py incluido en el repo, con las versiones fijadas en requirements_vision.txt. No hay soporte GGUF, Ollama, vLLM ni TGI documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bm-bohrium-24B-UltraChat-QLoRA | 24,0B (backbone NF4 + adaptador) | no disponible | no disponible | Hugging Face, 0 descargas | Experimental, sin benchmarks |
| minhlol/Bm-bohrium-7B-continued-QLoRA | 7B (aproximado) | no disponible | no disponible | Hugging Face | Modelo base declarado del adaptador |
| Alternativas multimodales de 7B-24B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo declarado explicitamente como prototipo experimental; el autor no garantiza reconocimiento de imagenes preciso ni respuestas fluidas.
- El backbone de 24B procede de la expansion de un checkpoint de 7B y no ha recibido pretraining completo a esa escala, lo que puede degradar la coherencia del lenguaje.
- Entrenamiento de vision muy corto: 623 actualizaciones y 226.776 tokens de respuesta, insuficientes para un ajuste robusto.
- Ausencia total de benchmarks publicos; la unica validacion es un held-out pequeno recogido en vision_validation.json.
- Licencia no declarada, lo que impide determinar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue.
- Idiomas limitados a ingles y vietnamita; no hay soporte declarado de castellano.
- Longitud de contexto no documentada, lo que impide planificar conversaciones de contexto largo.
- Riesgo de alucinacion elevado por el escaso entrenamiento y la falta de evaluacion; no apto para produccion sin validacion adicional.
- Sin soporte GGUF, Ollama, vLLM ni TGI; el despliegue requiere el script y las dependencias exactas del repo.
- Solo dos likes y cero descargas: no existe validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhlol/Bm-bohrium-24B-UltraChat-QLoRA
- Modelo base declarado: https://huggingface.co/minhlol/Bm-bohrium-7B-continued-QLoRA
- Repositorio de PEFT: https://github.com/huggingface/peft
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Documentacion de bitsandbytes (cuantizacion NF4): https://github.com/bitsandbytes-foundation/bitsandbytes
- Paper de UltraChat: https://arxiv.org/abs/2305.14233
- Dataset vi-alpaca: no disponible
