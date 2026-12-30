# dream-machine-ai/daughter-eim1-onnx

## Resumen

Daughter (EIM1) es un modelo de generacion de texto a nivel de caracter entrenado para poesia en chino, distribuido por el usuario dream-machine-ai en formato ONNX. Se trata de la conversion del checkpoint de PyTorch (safetensors) en el paso 400 publicado por Sauers, y esta pensado para experimentos de interpretabilidad y para ejecucion en navegador con ONNX Runtime Web.

El modelo es muy pequeno: 2 capas, 2 cabezas de atencion por capa, un MLP de 128 neuronas ReLU y un vocabulario de 384 caracteres. No genera texto de forma autonoma: devuelve log-probabilidades del siguiente caracter a partir de una secuencia fija de 128 IDs, de modo que el bucle de muestreo y la gestion de la ventana de contexto deben implementarse en la aplicacion.

Su relevancia es principalmente didactica: el checkpoint original procede del muestreador publico de poesia en HTML de OpenAI, lo que lo convierte en una pieza util para estudiar mecanismos de copia de contexto y para desplegar inferencia en cliente sin GPU. No obstante, la ausencia de licencia explicita sobre los pesos limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas, 2 cabezas de atencion por capa, MLP de 128 neuronas ReLU |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres (secuencia de entrada de ancho fijo) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX sin cuantizacion indicada) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible (la model card fuente indica que no se proporciona licencia para los pesos) |
| Formato de pesos | ONNX (archivo `daughter_eim1.onnx`) mas `config.json` con vocabulario y configuracion |

## Arquitectura y entrenamiento

Se trata de un transformer a nivel de caracter con 2 capas, 2 cabezas de atencion por capa y un MLP de 128 neuronas con activacion ReLU. El vocabulario contiene 384 caracteres. La entrada es `token_ids` de tipo int64 con forma `[batch, 128]` acompanada de `length` int64 `[batch]`, y la salida es `next_log_probs` con forma `[batch, 384]`, correspondiente al final del ultimo token valido de cada fila. La model card menciona un mecanismo de copia de contexto ("context-copy mechanism") como parte de la salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El checkpoint fuente corresponde al paso 400. La model card original indica que los pesos se extrajeron sin modificar del HTML del muestreador publico de poesia de OpenAI. El repositorio solo contiene el modelo convertido y el `config.json` necesario para mapear caracteres a IDs.

## Capacidades

- Generacion de texto a nivel de caracter en chino, orientada a poesia.
- Prediccion de log-probabilidades del siguiente caracter; el muestreo se realiza fuera del modelo.
- Mecanismo de copia de contexto en la salida.
- Ejecucion en navegador mediante ONNX Runtime Web.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No es multimodal: no hay vision ni audio.
- Capacidad multilingue limitada al chino, con vocabulario de 384 caracteres.

## Casos de uso

- Demos educativas de generacion de poesia en el navegador: sirve para mostrar un bucle autorregresivo completo (codificar prompt, rellenar a 128, leer log-probabilidades, muestrear y repetir) sin infraestructura de servidor.
- Experimentos de interpretabilidad: al haber un mecanismo de copia de contexto y solo 2 capas, es adecuado para analizar como el modelo reutiliza caracteres del prompt.
- Prototipado de interfaces cliente sin GPU: puede integrarse en paginas web con ONNX Runtime Web para ofrecer generacion de texto ligera.
- Docencia sobre transformers: un modelo de 384 caracteres de vocabulario y ventana corta permite estudiar embeddings, atencion y decodificacion con cargas computacionales minimas.
- Pruebas de pipelines ONNX: util como caso de prueba para validar exportacion, carga de `config.json` y manejo de `length` en entornos de inferencia.
- Investigacion sobre sesgos y comportamiento de modelos de lenguaje en regimen de muy bajos parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; con 2 capas, 2 cabezas y un MLP de 128 neuronas, la huella es muy pequena y cabe en CPU.
- GPU recomendadas: ninguna en concreto; el modelo esta disenado para ejecucion en navegador con ONNX Runtime Web o en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: ONNX Runtime Web en navegador, ONNX Runtime en Python, cualquier Runtime compatible con ONNX. No se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al requerir una llamada por caracter, el coste dominante es el bucle de generacion.

## Comparativa con modelos similares

No disponible: no se proporcionan modelos comparables con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: la model card fuente indica que no se otorga licencia sobre los pesos, por lo que su uso comercial no esta autorizado de forma explicita.
- El modelo no muestrea texto por si mismo; hay que implementar el bucle de generacion y la gestion de la ventana de contexto en la aplicacion.
- Contexto muy corto (128 caracteres) y vocabulario de 384 caracteres, lo que restringe la expresividad.
- Solo soporta chino; no hay capacidades multilingues.
- No hay datos publicados de evaluacion, por lo que la calidad de la generacion no esta cuantificada.
- El checkpoint corresponde al paso 400; se desconoce si existe un entrenamiento completo o si era un estado intermedio.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o comportamiento fuera de dominio.
- Para ejecucion en navegador, es necesario servir el modelo y `config.json` desde un servidor HTTP; abrir la pagina con `file://` impide la carga.
