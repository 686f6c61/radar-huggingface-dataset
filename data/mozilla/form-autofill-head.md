# Mozilla/form-autofill-head

## Resumen

`Mozilla/form-autofill-head` es una cabeza de clasificación (fusion head) que forma parte del sistema de autocompletado de formularios del navegador Firefox. No es un modelo de lenguaje generativo, sino un componente especializado que recibe embeddings precalculados por un codificador (el modelo `Mozilla/form-autofill-embed`) y produce logits sobre 66 clases para decidir qué valor debe rellenarse en un campo de formulario web. Lo desarrolla Mozilla y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema muy concreto: la clasificación semántica de campos de formulario en la web (nombre, correo, dirección, teléfono, etc.) a partir del contexto textual del propio campo y de sus vecinos. La arquitectura es deliberadamente mínima: dos capas lineales con activación GELU (1920→384→66), en fp32, empaquetada como un único fichero ONNX de 3,05 MB. Esa simplicidad es intencionada: el objetivo es ejecutarse en el navegador del usuario vía `transformers.js` con un coste computacional despreciable.

Su relevancia radica en que ejemplifica el patrón de despliegue de IA en el cliente (on-device): modelos pequeños, cuantizados o en fp32, que corren localmente sin enviar datos a servidores. La cabeza se publica con verificación numérica frente a la versión de referencia en safetensors (diferencia máxima de logits de 8,1e-6 y cero discrepancias de argmax sobre 2.560 muestras), lo que garantiza paridad funcional entre el formato de referencia y el formato ONNX desplegado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red feed-forward de dos capas lineales con activación GELU (1920→384→66); cabeza de fusión sobre embeddings BERT |
| Parametros totales | Aproximadamente 762.000 (1920×384 + 384 + 384×66 + 66) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del codificador `form-autofill-embed`; la cabeza opera sobre un vector fusionado de 1920 dimensiones) |
| Tipos de cuantizacion | No disponible (el modelo se publica en fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero único, 3,05 MB); existe versión de referencia en safetensors |

## Arquitectura y entrenamiento

La cabeza es una red neuronal totalmente conectada de dos capas: `Linear(1920→384) → GELU → Linear(384→66)`, en precisión fp32. La entrada es un vector `fused` de 1920 dimensiones construido por concatenación de cinco componentes de 384 dimensiones cada uno: el embedding del campo actual (`e_cur`), el del campo anterior (`e_prev`), el del siguiente (`e_next`), y las diferencias `e_cur−e_prev` y `e_cur−e_next`. Esta construcción permite a la cabeza razonar sobre el contexto posicional del campo dentro del formulario, no solo sobre su texto aislado.

La salida son logits sobre 66 clases, que corresponden a los tipos de campo que el autocompletado de Firefox reconoce. El modelo se distribuye como un único fichero ONNX y debe emparejarse con el codificador `Mozilla/form-autofill-embed` en la revisión correspondiente, ya que la cabeza espera exactamente el espacio de embeddings de 384 dimensiones que produce ese codificador. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino adicionales (RLHF, DPO); la model card remite a la del codificador para esos detalles.

## Capacidades

- Clasificación de campos de formulario en 66 categorías a partir de embeddings contextuales.
- Fusión de información del campo actual con los campos adyacentes (anterior y siguiente) mediante concatenación de embeddings y diferencias.
- Ejecución en el navegador del cliente vía `transformers.js` y ONNX Runtime Web, sin envío de datos a servidores.
- Inferencia en fp32 con un coste computacional mínimo (dos multiplicaciones de matrices pequeñas).
- Paridad numérica verificada con la versión de referencia en safetensors (máx. diferencia de logits 8,1e-6, cero discrepancias de argmax sobre 2.560 muestras).
- No soporta generación de texto, tool calling, agentes, visión ni audio; es un clasificador puro.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Autocompletado de formularios en Firefox: la cabeza recibe el embedding del campo enfocado y de sus vecinos y predice el tipo de dato (nombre, correo, dirección, tarjeta, etc.) para que el navegador rellene el valor correspondiente. Es su uso nativo y el motivo de su publicación.
- Extensiones de navegador que rellenan formularios de terceros: cualquier extensión que use `transformers.js` puede cargar esta cabeza junto con el codificador y ofrecer autocompletado local sin backend.
- Procesamiento de formularios en el cliente en aplicaciones web: una web puede integrar el par codificador+cabeza para etiquetar campos de sus propios formularios en el navegador, reduciendo la latencia y evitando exponer datos del usuario.
- Normalización de datos de entrada en pipelines de extracción: dado un HTML de formulario, el sistema puede clasificar cada campo antes de enviar los valores a un backend, mejorando la calidad de los datos estructurados.
- Testing y auditoría de accesibilidad: clasificar automáticamente los campos de un formulario permite detectar campos sin etiqueta semántica correcta o con tipos mal declarados.
- Investigación en clasificación de campos web: la arquitectura de fusión con diferencias de embeddings sirve como baseline ligero y reproducible para experimentos de etiquetado de formularios.
- Despliegue en entornos con recursos muy limitados: al ser un ONNX de 3 MB y dos capas lineales, puede ejecutarse en dispositivos de gama baja o en contextos donde no se puede instalar un runtime de inferencia pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificación de paridad numérica con la versión de referencia en safetensors (diferencia máxima de logits de 8,1e-6 y cero discrepancias de argmax sobre 2.560 muestras), que es una comprobación de equivalencia, no una métrica de calidad de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (el fichero ONNX pesa 3,05 MB y los tensores intermedios son de tamaño despreciable).
- GPU recomendadas: no requiere GPU; está pensado para ejecutarse en CPU, incluido el navegador.
- Cabe en cualquier GPU consumer, e incluso en dispositivos móviles y navegadores sin aceleración por hardware.
- Opciones de despliegue: ONNX Runtime Web vía `transformers.js`, ONNX Runtime (CPU/GPU), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles de forma publicada; por el tamaño de las operaciones (dos multiplicaciones de matrices de 1920×384 y 384×66) se espera una latencia de microsegundos a milisegundos por lote en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación de campos de formulario con la misma arquitectura de fusión ni con el mismo contrato de despliegue (ONNX + `transformers.js`). La comparación con el propio codificador `Mozilla/form-autofill-embed` no procede, ya que son componentes complementarios del mismo sistema, no alternativas.

## Limitaciones y advertencias

- El modelo no es autónomo: requiere el codificador `Mozilla/form-autofill-embed` en la revisión exacta con la que fue entrenado; usar otra revisión puede invalidar los embeddings de entrada.
- La entrada debe ser exactamente el vector `fused` de 1920 dimensiones en el formato documentado; no acepta texto en bruto ni HTML.
- Es un clasificador cerrado de 66 clases: no puede etiquetar campos fuera de ese conjunto y no genera texto explicativo.
- No hay información publicada sobre sesgos, cobertura idiomática ni dominios de formularios evaluados; el rendimiento en formularios atípicos o en idiomas distintos del inglés no está documentado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en campos ambiguos o con contexto insuficiente.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones del codificador asociado, que puede tener su propia licencia.
- El número de descargas (64) y de likes (1) es muy bajo, lo que sugiere poca validación por parte de la comunidad fuera de Mozilla; para producción conviene realizar una evaluación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/form-autofill-head
- Codificador asociado: https://huggingface.co/Mozilla/form-autofill-embed
- `transformers.js`: https://github.com/huggingface/transformers.js
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Firefox (sitio oficial): https://www.mozilla.org/firefox/
- Mozilla (sitio oficial): https://www.mozilla.org/
