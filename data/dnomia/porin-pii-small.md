# dnomia/porin-pii-small

## Resumen

Porin-PII small es un modelo de clasificación de tokens (token classification) desarrollado por dnomia, diseñado para detectar datos personales (PII) en notas de pedidos, mensajes de soporte e instrucciones de entrega de comercio electrónico en turco e inglés. Su propósito es permitir el enmascarado de información sensible antes de que el texto salga del entorno del usuario, con un enfoque de privacidad por diseño que prioriza la ejecución local en el navegador mediante onnxruntime-web (WebAssembly) sin necesidad de servidor.

El modelo ocupa 18,6 MB y se basa en un cuerpo MiniLMv2 multilingüe L6-H384 con vocabulario SentencePiece podado a 24.000 piezas y matriz de embeddings factorizada a rango 128, cuantizado dinámicamente a int8 por canal (manteniendo en float32 las matrices de salida de las capas feed-forward 0 y 2). Detecta cinco categorías: PERSON, ADDRESS, PHONE, EMAIL e ID_NUMBER, combinando el modelo neuronal con reglas de formato y guardas heurísticas para evitar falsos positivos en nombres de producto, marcas, cupones y números de pedido.

Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en cliente para cumplimiento de privacidad en flujos de e-commerce, con mediciones internas publicadas que comparan su rendimiento frente a modelos mayores como newmean-ai/pii y matriks-mask, y con una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniLMv2 multilingüe L6-H384 (transformer encoder de 6 capas, dimensión oculta 384) |
| Parametros totales | no disponible (tamaño del archivo ONNX: 18.613.230 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámico por canal (con matrices de salida de capas feed-forward 0 y 2 en float32) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) + vocabulario SentencePiece (`sentencepiece.bpe.model`) |

## Arquitectura y entrenamiento

El modelo emplea un encoder transformer MiniLMv2 multilingüe de 6 capas y dimensión oculta 384, con vocabulario SentencePiece podado a 24.000 piezas y tabla de embeddings factorizada a rango 128. La cuantización es int8 dinámica por canal, excepto las matrices de salida de las capas feed-forward 0 y 2, que se mantienen en float32. La entrada son `input_ids` y `attention_mask`, y la salida son logits sobre 11 clases BIO (Begin, Inside, Outside) para las cinco categorías de PII.

El entrenamiento se realizó en tres rondas adicionales sobre notas sintéticas dirigidas a corregir los fallos de la versión 0.1.x: nombres de producto y color que coinciden con nombres propios, reseñas informales, notas densas en números de pedido, nombres de ciudad interpretados como direcciones y nombres en minúscula en chats. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset. La versión 0.2.0 publicada corresponde a la semilla 237 de tres entrenamientos; las semillas 238 y 239 se muestran solo para medir dispersión. El modelo completo `dnomia/porin-pii` no se actualizó porque su nueva versión encontró menos valores personales turcos que 0.1.x en el conjunto de comparación (633 frente a 644 de 705).

El pipeline de referencia en JavaScript (`js/pipeline.js`) implementa normalización, tokenizador con offsets de byte, ventaneo, decodificador, reglas de formato y guardas. Las mediciones publicadas corresponden al modelo más decodificador más reglas y guardas, no al modelo aislado.

## Capacidades

- Detección de entidades PII en texto libre: PERSON (nombres y apellidos), ADDRESS (calle, número, edificio, piso, barrio, distrito, código postal), PHONE (fijos y móviles), EMAIL e ID_NUMBER (identidad nacional, fiscal, pasaporte, permiso de conducir).
- Clasificación de tokens con etiquetado BIO sobre 11 clases.
- Combinación de modelo neuronal con reglas de formato para PHONE, EMAIL e ID_NUMBER.
- Guardas heurísticas activadas por defecto: números junto a palabras de pedido, factura o seguimiento no se leen como teléfono o ID; números fiscales y de registro de empresa con indicador de empresa permanecen visibles; códigos de cupón tras palabra de promoción o cupón no se enmascaran como nombre o dirección.
- Ejecución en navegador mediante onnxruntime-web con WebAssembly, sin servidor.
- Soporte multilingüe limitado a turco e inglés.
- No dispone de tool calling, modo de razonamiento, visión ni audio: es un modelo de clasificación de tokens, no generativo.

## Casos de uso

- Enmascarado de PII en el navegador antes de enviar notas de pedido a un backend: el modelo se ejecuta localmente con onnxruntime-web y devuelve spans con offsets de byte en UTF-8, de modo que el frontend puede sustituir nombres, direcciones y teléfonos antes de que el texto salga del dispositivo.
- Atención al cliente automatizada: permite redactar mensajes de soporte en turco e inglés eliminando datos personales del cliente antes de pasarlos a un sistema de ticketing o a un modelo generativo externo, reduciendo la exposición de datos.
- Cumplimiento de privacidad en e-commerce: integrado en el pipeline de ingesta de notas de entrega, detecta direcciones y teléfonos para aplicar políticas de retención o anonimización antes de almacenar en bases de datos analíticas.
- Procesamiento de reseñas y chats informales: las guardas evitan enmascarar nombres de producto, marcas o ciudades, manteniendo la utilidad del texto tras el enmascarado en reseñas y conversaciones de chat.
- Filtrado previo en formularios de devolución o reclamación: el modelo identifica números de identidad y fiscales en texto libre escrito por el usuario, permitiendo validar o redactar antes de registrar la incidencia.
- Despliegue en entornos con restricciones de red o dispositivos de bajos recursos: al ocupar 18,6 MB y ejecutarse en WebAssembly, es adecuado para aplicaciones web progresivas o extensiones de navegador que no pueden depender de un servicio remoto.
- Anonimización de conjuntos de datos sintéticos o de validación: útil para generar corpus de entrenamiento o evaluación con PII enmascarada en turco e inglés sin recurrir a infraestructura de servidor.

## Benchmarks y rendimiento

Las mediciones son internas, no auditadas de forma independiente, y se realizaron sobre datos sintéticos. "Found" significa que todos los caracteres del valor fueron enmascarados. La columna 0.2.0 corresponde a la semilla 237; las semillas 238 y 239 se muestran para dispersión.

| Linea | 0.2.0 (s237) | s238 | s239 | 0.1.x | newmean large | newmean medium | matriks-mask | Requerido |
|---|---|---|---|---|---|---|---|---|
| Notas turcas must-keep dañadas (de 120) | 7 | 5 | 9 | 25 | | | | como máximo 6: no cumplido |
| Notas inglesas must-keep dañadas (de 120) | 0 | 2 | 1 | 13 | | | | como máximo 6: cumplido |
| Conjunto de comparación turco, valores encontrados (de 705) | 623 | 624 | 620 | 612 | 602 | 568 | 608 | |
| Conjunto de comparación turco, notas limpias enmascaradas (de 150) | 6 | 13 | 12 | 27 | 121 | 113 | 25 | como máximo 5%: solo s237 cumple |
| Conjunto de comparación inglés, valores encontrados (de 904) | 857 | 861 | 855 | 835 | 836 | 840 | 108 | |
| Conjunto de comparación inglés, notas limpias enmascaradas (de 150) | 13 | 18 | 11 | 24 | 78 | 64 | 27 | como máximo 5%: no cumplido |

Otros conjuntos, con el mismo evaluador para ambos archivos:

| Conjunto | 0.2.0 | 0.1.x |
|---|---|---|
| Conjunto independiente de notas de pedido, mitad de control, encontrados (EN 182, TR 191) | 178, 183 | 170, 179 |
| Conjunto de direcciones turcas, valores encontrados (de 226) | 207 | 201 |
| Notas largas, encontrados TR (154) / EN (147) | 142 / 131 | 141 / 126 |
| Notas largas, notas limpias enmascaradas TR (25) / EN (25) | 4 / 4 | 4 / 7 |
| Reseñas públicas sin datos personales, enmascaradas (de 1.968) | 76 | 89 |
| Números de referencia de empresa enmascarados, inglés (de 296) / turco (de 144) | 8 / 13 | 21 / 16 |
| Notas limpias enmascaradas en esos conjuntos, inglés (de 70) / turco (de 40) | 5 / 8 | 10 / 14 |
| Muestra OpenPII inglés, 300 notas, 1.069 valores | 922 encontrados, IDs 203 de 253 | 876, 173 |

OpenPII corresponde a `ai4privacy/pii-masking-openpii-1.5m`, split de validación, CC BY 4.0, crédito a Ai4Privacy / Ai Suisse SA; no se usó para entrenamiento. newmean large y medium son `newmean-ai/pii` (Apache-2.0) con sus ajustes recomendados; matriks-mask 0.4.1 (motor turco) con perfil balanced.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX ocupa 18,6 MB; en ejecución en WebAssembly el consumo de memoria es del orden de decenas de MB, adecuado para cualquier navegador moderno.
- GPU recomendadas: no requiere GPU; está diseñado para ejecución en CPU mediante WebAssembly (onnxruntime-web).
- Cabe en cualquier dispositivo con navegador, incluidos móviles y equipos de bajos recursos; no necesita GPU de consumo.
- Opciones de despliegue: onnxruntime-web con execution provider `wasm` en navegador; el pipeline de referencia en JavaScript (`js/pipeline.js`) incluye normalización, tokenizador, ventaneo, decodificador, reglas de formato y guardas. Para servidor, el autor remite a la versión mayor `dnomia/porin-pii`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (conjunto comparación TR, encontrados de 705) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| porin-pii-small 0.2.0 (s237) | 18,6 MB ONNX (MiniLMv2 L6-H384) | no disponible | 623 | Apache-2.0 | Hugging Face, ejecución en navegador |
| porin-pii 0.1.x (versión mayor, servidor) | no disponible | no disponible | 612 | Apache-2.0 | Hugging Face |
| newmean-ai/pii large | no disponible | no disponible | 602 | Apache-2.0 | Hugging Face |
| newmean-ai/pii medium | no disponible | no disponible | 568 | Apache-2.0 | Hugging Face |
| matriks-mask 0.4.1 (motor turco, perfil balanced) | no disponible | no disponible | 608 | no disponible | no disponible |

En notas limpias enmascaradas del conjunto turco (de 150), porin-pii-small 0.2.0 (s237) obtiene 6, frente a 27 de 0.1.x, 121 de newmean large, 113 de newmean medium y 25 de matriks-mask. En inglés, porin-pii-small obtiene 13, frente a 24 de 0.1.x, 78 de newmean large, 64 de newmean medium y 27 de matriks-mask.

## Limitaciones y advertencias

- Uso restringido a campos de texto libre; no debe aplicarse a campos estructurados.
- Sesgos conocidos: en el conjunto must-keep turco de 120 notas con nombres de producto y tienda que también son nombres propios, la semilla 237 daña 7 notas, por encima del requisito de como máximo 6; las semillas 238 y 239 dan 5 y 9, lo que indica variabilidad entre entrenamientos.
- Riesgo de falsos positivos: en el conjunto de comparación inglés, 13 de 150 notas limpias quedan enmascaradas, por encima del requisito del 5%; en el turco, solo la semilla 237 cumple (6 de 150).
- Riesgo de falsos negativos: en el conjunto de comparación turco se encuentran 623 de 705 valores; en el inglés, 857 de 904; en OpenPII inglés, 922 de 1.069 valores, con IDs 203 de 253.
- Limitación de idioma: solo turco e inglés; no hay soporte declarado para otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; no se declaran restricciones adicionales.
- Caveat de producción: las mediciones son internas y no auditadas de forma independiente, y se basan en datos sintéticos; no se usaron datos de clientes reales. El modelo aislado no es el producto: los resultados dependen del decodificador, las reglas de formato y las guardas implementadas en `js/`.
- El modelo completo `dnomia/porin-pii` no se actualizó a 0.2.0; para despliegues en servidor debe considerarse la versión 0.1.x con sus métricas propias.
- Los archivos `model.onnx` y `sentencepiece.bpe.model` deben usarse juntos; el vocabulario difiere del de 0.1.x.
- No se debe prenormalizar el texto antes de pasarlo al pipeline; debe entregarse el texto original.

## Enlaces

- Hugging Face: https://huggingface.co/dnomia/porin-pii-small
- Modelo de servidor: `dnomia/porin-pii` (referenciado en la model card, sin URL directa proporcionada)
- Conjunto OpenPII: `ai4privacy/pii-masking-openpii-1.5m` (referenciado en la model card, sin URL directa proporcionada)
- Modelo comparable: `newmean-ai/pii` (referenciado en la model card, sin URL directa proporcionada)
- No se han proporcionado enlaces a papers, blogs, repositorios ni demos adicionales en la información disponible.
