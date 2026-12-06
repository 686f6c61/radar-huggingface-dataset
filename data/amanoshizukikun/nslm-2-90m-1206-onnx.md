# AmanoShizukikun/NSLM-2-90M-1206-ONNX

## Resumen

NSLM-2-90M-1206-ONNX es la exportación al formato ONNX del modelo de lenguaje NSLM-2-90M-1206, desarrollado por el usuario independiente AmanoShizukikun. Se trata de un modelo de generación de texto de tipo conversacional y muy pequeno (90 millones de parametros), pensado para ejecutarse en dispositivos con recursos limitados como telefonos moviles y CPUs, y con enfasis en el chino tradicional, aunque tambien cubre ingles y japones. Esta version ONNX es relevante porque permite desplegar el modelo sin depender de PyTorch, usando onnxruntime, con dos variantes de precision (int8 y fp32) y grafos separados de prefill y decode optimizados para inferencia en hardware modesto.

El modelo no es un transformer de gran escala ni compite en la liga de los modelos frontier; su proposito es ofrecer una alternativa ligera y autoalojada para generacion de texto conversacional en entornos edge. La model card remite al modelo base para la descripcion completa de entrenamiento, datos y evaluacion, y aqui solo se documenta la conversion a ONNX. La ventana de contexto del KV cache es configurable, con 4.096 tokens por defecto y un maximo de 65.536.

La ficha se centra en lo que la informacion disponible permite afirmar. Cualquier dato no publicado (parametros exactos de arquitectura, composicion del dataset, resultados de benchmarks) se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NSLM-2-90M-1206; exportacion ONNX con grafos prefill y decode) |
| Parametros totales | 90M (segun el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | KV cache dinamico compartido: 4.096 por defecto, hasta 65.536 |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de pesos) y fp32 |
| Idiomas soportados | chino (tradicional), ingles, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx prefill, decode.onnx opcional, ns_export.json, capabilities.json) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base NSLM-2-90M-1206 (tipo de transformer, numero de capas, dimensiones de atencion, etc.). Lo que si se documenta es el proceso de exportacion a ONNX: se generan dos grafos, `model.onnx` como grafo de prefill y `decode.onnx` como grafo opcional de generacion token a token, con un KV cache compartido de longitud dinamica. El grafo de decode aporta aproximadamente un 30% mas de velocidad de generacion a costa de mayor espacio en disco y memoria.

Respecto al entrenamiento, la model card remite explicitamente al modelo base para datos de entrenamiento, evaluacion y limitaciones, por lo que no se dispone aqui de numero de tokens, composicion del dataset ni si hubo RLHF/DPO. La unica informacion tecnica concreta de esta version es la medicion de fidelidad de la conversion: la salida int8 coincide con PyTorch en el 57% de los siguientes tokens medidos sobre 40 posiciones de texto en chino, ingles y japones, mientras que fp32 alcanza el 100%. La tasa de aprobacion de int8 en el conjunto de evaluacion interno es solo aproximadamente un 1% inferior a la de fp32.

## Capacidades

- Generacion de texto conversacional en chino tradicional, ingles y japones.
- Inferencia en CPU y dispositivos moviles mediante onnxruntime, sin dependencia de PyTorch.
- Soporte de un grafo de decode opcional para acelerar la generacion token a token.
- Gestion de KV cache dinamico con contexto configurable hasta 65.536 tokens.
- Tabla de herramientas aprendidas documentada en `capabilities.json` (soporte de tool calling segun la model card, aunque el detalle no se especifica).
- Integracion con la aplicacion NS-LM para Android y Windows, con descarga directa del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes conversacionales en movil: la aplicacion NS-LM para Android y Windows puede descargar el repositorio directamente y ejecutar el modelo int8 (161 MB) en el dispositivo, sin conexion a servidores externos.
- Despliegue en placas ARM: el servidor de inferencia `scripts/deploy/nslm_server.py` funciona en placas como la RK3399, lo que permite montar un servicio de generacion de texto en hardware de bajo coste.
- Prototipado rapido en Python: mediante `nslm.runtime.engine.load_engine(<carpeta>, backend="onnx")` con onnxruntime se puede integrar el modelo en scripts y pipelines de prueba sin instalar PyTorch.
- Generacion de texto en chino tradicional: adecuado para aplicaciones dirigidas a Taiwan, Hong Kong o comunidades que usan caracteres tradicionales, donde otros modelos pequenos suelen estar sesgados al chino simplificado.
- Chat multi-turno ligero: el KV cache dinamico de hasta 65.536 tokens permite mantener conversaciones con historial amplio dentro de las limitaciones de un modelo de 90M.
- Educacion e investigacion: modelo de tamano reducido para experimentar con exportacion ONNX, cuantizacion int8 y comparacion de fidelidad frente a PyTorch en entornos docentes.
- Filtrado o clasificacion de texto en edge: al ser un modelo pequeno y autoalojado, puede usarse para tareas auxiliares de generacion corta en dispositivos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de coincidencia del siguiente token frente a PyTorch: 57% para int8 y 100% para fp32, medida sobre 40 posiciones de texto en chino, ingles y japones. La model card indica ademas que int8 obtiene una tasa de aprobacion aproximadamente un 1% inferior a fp32 en el conjunto de evaluacion interno del autor, pero no se publican los valores absolutos.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues, ya que el modelo esta pensado para CPU; en GPU, el peso int8 ocupa 161 MB y el fp32 425 MB, mas el grafo de decode (174 MB int8, 17 MB fp32).
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y dispositivos moviles. Cualquier GPU con onnxruntime puede ejecutarlo, pero no se documenta rendimiento en GPU.
- Cabe en GPU de consumo: si, con amplio margen, dado el tamano de 90M de parametros; incluso las GPU integradas o de gama baja pueden albergarlo.
- Opciones de despliegue: onnxruntime (Python), aplicacion NS-LM (Android y Windows), servidor de inferencia `scripts/deploy/nslm_server.py` para ARM (probado en RK3399).
- Latencia y throughput: no se publican cifras concretas; solo se indica que el grafo de decode es aproximadamente un 30% mas rapido en generacion que el de prefill.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de categoria (modelos pequenos para edge), podrian considerarse familias como Qwen2.5-0.5B o SmolLM2-135M, pero no se han facilitado sus metricas en esta busqueda y no se deben inventar cifras.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NSLM-2-90M-1206-ONNX | 90M | hasta 65.536 (KV cache) | Apache-2.0 | ONNX |
| Alternativas de categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo base tiene solo 90M de parametros, por lo que su calidad de generacion y su capacidad de razonamiento seran limitadas en comparacion con modelos de mayor tamano.
- La cuantizacion int8 reduce la fidelidad frente a PyTorch al 57% de coincidencia en el siguiente token; para maxima fidelidad debe usarse la variante `fp32/`.
- La model card incluye la etiqueta `not-for-all-audiences`, lo que sugiere que el modelo puede generar contenido no apto para todos los publicos; se recomienda moderacion en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos, agravado por la falta de benchmarks publicados.
- El soporte multilingue se limita a chino, ingles y japones; no se garantiza un buen rendimiento en castellano.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el integrador.
- El modelo no es adecuado para tareas que requieran conocimiento factual preciso, razonamiento complejo o contextos muy largos con alta fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206-ONNX
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206
- Repositorio GitHub del runtime: https://github.com/AmanoShizukikun/NSLM-2
