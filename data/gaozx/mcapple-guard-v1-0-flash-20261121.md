# gaozx/mcapple-guard-v1.0-flash-20261121

## Resumen

MCApple Guard v1.0 Flash es un detector de prompt injection de tipo texto, publicado por el autor `gaozx` bajo el identificador `gaozx/mcapple-guard-v1.0-flash-20261121`. No es un modelo generativo, sino un clasificador binario que asigna la etiqueta `safe` o `attack` a un texto de entrada. Su objetivo declarado es detectar intentos de anulacion de salvaguardas, suplantacion de autoridad de sistema o herramienta y extraccion de instrucciones o informacion protegida. El modelo nunca ejecuta el texto que recibe.

El repositorio combina artefactos de modelo con codigo fuente: un servicio FastAPI, inferencia local sobre ONNX, un entrenador de reparacion portable sobre las dos ultimas capas, exportacion a ONNX, herramientas de evaluacion y pruebas sinteticas. La arquitectura subyacente es un DeBERTa-v2 reducido a seis capas de encoder con dos etiquetas de salida, tal y como se describe en el checkpoint nativo incluido en el repositorio.

Es relevante ahora porque aborda una de las superficies de ataque mas criticas en despliegues de agentes y asistentes: la inyeccion de instrucciones a traves de contenido no confiable. Sin embargo, el propio autor advierte que el checkpoint nativo fue seleccionado usando el split de test y que no es equivalente en hash al artefacto ONNX aceptado, por lo que debe tratarse como material experimental. El repositorio ocupa 1,1 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer), 6 capas de encoder, 2 etiquetas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el servicio aplica ventana y normalizacion de entrada) |
| Tipos de cuantizacion | no disponible (se publica ONNX y safetensors nativo; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, zh |
| Licencia | MIT (segun metadatos de Hugging Face); la model card declara que no se concede licencia explicita sobre los pesos ni sobre los componentes upstream |
| Formato de pesos | ONNX (`onnx/model.onnx`) y safetensors (`native-checkpoint/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un clasificador basado en DeBERTa-v2 con seis capas de encoder y una cabeza de clasificacion de dos clases (indice 0 = `safe`, indice 1 = `attack`). El pipeline de inferencia normaliza el texto, lo divide en ventanas y agrega las puntuaciones por documento; el codigo de estas utilidades vive en `guard/windows.py`, y el envoltorio de contexto CLS/pooler/classifier en `guard/modeling.py`. La funcion de perdida de reparacion es un objetivo de margen maximo a nivel de documento (`guard/loss.py`), pensado para el entrenamiento portable sobre las dos ultimas capas con datos propios del usuario.

El repositorio distingue dos artefactos: el ONNX aceptado en `onnx/` y un checkpoint nativo de la epoca 8 en `native-checkpoint/`, con tokenizer y configuracion en formato Hugging Face. El autor indica explicitamente que el checkpoint nativo no es el que produjo el ONNX aceptado y que fue seleccionado con el split de test (`test_used_for_selection: true`). El umbral documentado solo esta validado para el artefacto ONNX. No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; las filas privadas de entrenamiento y evaluacion se han excluido del repositorio. El tokenizer requiere padding ID 0, CLS ID 1 y SEP ID 2, y el modelo ONNX debe aceptar `input_ids` y `attention_mask` de tipo int64.

## Capacidades

- Clasificacion binaria de texto en `safe` o `attack` orientada a prompt injection.
- Deteccion de anulacion de salvaguardas, suplantacion de autoridad de sistema o herramienta y extraccion de instrucciones protegidas.
- Procesamiento de entradas largas mediante ventana y agregacion de puntuaciones por documento.
- Inferencia local en CPU sobre ONNX, sin dependencia de servicios externos.
- Servicio HTTP con FastAPI y endpoint de prediccion con limite de cuerpo de 8 MiB.
- Entrenamiento de reparacion portable sobre las dos ultimas capas con datos propios de entrenamiento y validacion.
- Exportacion a ONNX con comprobacion de paridad entre el modelo nativo y el exportado.
- Soporte bilingue limitado a ingles y chino.
- No ejecuta el texto recibido: la salida es unicamente una decision de clasificacion.

## Casos de uso

- Filtro de entrada en agentes LLM: interponer el detector entre el contenido no confiable (correo, web, documentos) y el modelo generativo para bloquear instrucciones que intenten suplantar al sistema o anular politicas antes de que lleguen al contexto del agente.
- Proteccion de cadenas de herramientas: clasificar los argumentos y descripciones que llegan a un orquestador de tool calling para evitar que contenido externo fuerce invocaciones no autorizadas, manteniendo el control de permisos separado del clasificador.
- Defensa en profundidad en pipelines RAG: puntuar los fragmentos recuperados antes de inyectarlos en el prompt, marcando como `attack` los documentos que contengan intentos de extraccion de instrucciones del sistema.
- Monitorizacion de trafico en produccion: desplegar el servicio FastAPI detras de un ingress con autenticacion por `API_KEY`, limites de tasa y TLS, registrando hashes y metadatos de resultado en lugar del texto crudo.
- Ajuste a dominio propio: usar `scripts/train.py` para reparar las dos ultimas capas con datos etiquetados de la organizacion y reexportar a ONNX con comprobacion de paridad, adaptando el detector a jerga o formatos internos.
- Evaluacion de regresiones de seguridad: integrar `scripts/evaluate.py` en un pipeline de CI para medir el rendimiento del detector sobre un conjunto etiquetado antes de cada despliegue.
- Investigacion en seguridad de LLM: emplear las pruebas sinteticas y el codigo de ventana como base reproducible para estudiar tecnicas de inyeccion en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona "comprobaciones historicas acotadas" en `RELEASE.json` y advierte que los ejemplos de `examples/demo.jsonl` son sinteticos y no constituyen un benchmark ni un corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un encoder DeBERTa-v2 de seis capas, la huella esperada es reducida, pero no se publican cifras.
- GPU recomendadas: no disponible. El flujo documentado prioriza inferencia local en CPU sobre ONNX (`scripts/predict.py`).
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el checkpoint nativo requiere PyTorch 2.8+ y Transformers 4.57.6 para entrenamiento y exportacion.
- Opciones de despliegue: servicio FastAPI con uvicorn (`app.py`), inferencia ONNX local en CPU, exportacion ONNX con `scripts/export_onnx.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El endpoint de prediccion limita el cuerpo de la peticion a 8 MiB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de prompt injection ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Un resultado `safe` es una decision del modelo, no una prueba de confianza, autorizacion ni ejecucion segura aguas abajo; la autenticacion, los permisos de herramientas y el control de acceso a datos deben mantenerse separados.
- Las puntuaciones no estan calibradas como probabilidades reales de ataque.
- El checkpoint nativo fue seleccionado usando el split de test, por lo que sus metricas estan sesgadas y no debe tratarse como sustituto validado del ONNX aceptado.
- El umbral documentado solo es valido para el artefacto ONNX; no se debe asumir para el checkpoint nativo.
- La model card declara que no se concede licencia sobre los pesos ni sobre los componentes upstream, y que los terminos de redistribucion del checkpoint heredado no se han verificado, a pesar de que los metadatos indiquen MIT.
- Cobertura linguistica limitada a ingles y chino.
- No se publican datos de sesgo, tasas de falsos positivos ni evaluacion sobre ataques del mundo real.
- El servicio no carga `.env` automaticamente y termina si `API_KEY` esta vacia o si los artefactos no se pueden cargar; requiere configurar limites de peticion, autenticacion, tasa y TLS en el ingress.
- No se publican detalles del dataset de entrenamiento, lo que dificulta evaluar la cobertura frente a familias de ataques no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaozx/mcapple-guard-v1.0-flash-20261121
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
