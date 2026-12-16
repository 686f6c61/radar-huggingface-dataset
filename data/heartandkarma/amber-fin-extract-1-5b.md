# heartandkarma/amber-fin-extract-1.5b

## Resumen

amber-fin-extract-1.5b es un modelo de extraccion de informacion financiera desarrollado por heartandkarma, obtenido mediante fine-tuning con LoRA sobre Qwen/Qwen2.5-1.5B-Instruct. Su proposito es convertir texto OCR ruidoso procedente de extractos bancarios, confirmaciones de tarifas de transporte, facturas de transportistas y recibos comerciales en un unico objeto JSON con importes expresados en centavos enteros, sin prosa, sin decimales como cadenas y sin omitir lineas de detalle.

El modelo esta disenado para pipelines de cuentas a pagar y auditoria de transporte que necesitan cuadrar al centimo. Con 1.543.714.304 parametros y una ventana de contexto de 1024 tokens, es un modelo pequeno orientado a una tarea muy acotada: copiar los numeros correctos en las claves correctas bajo esquemas fijos. Su relevancia radica en que un modelo de 1.5B puede ejecutarse en hardware modesto (incluso en GPU de consumo o via GGUF/Ollama) mientras logra, segun el autor, un 100% de coincidencia exacta en su benchmark interno de documentos con disenos no vistos en entrenamiento.

La informacion disponible procede de la model card del autor y de los metadatos del Hub. No se han encontrado fuentes independientes que verifiquen los resultados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning LoRA sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (longitud maxima usada en entrenamiento; no se especifica contexto nativo) |
| Tipos de cuantizacion | bf16 (pesos originales); GGUF Q4_K_M (~1.0 GB) y Q8_0 (~1.6 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (Ollama/llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2 con 1.543.714.304 parametros. El ajuste se realizo con LoRA de rango r=16 y alpha=32 aplicado a todas las proyecciones lineales, en precision bf16, durante 2.0 epocas, con tasa de aprendizaje 0.0002 y longitud maxima de 1024 tokens, sobre una unica GPU NVIDIA L4.

Los datos de entrenamiento provienen del dataset heartandkarma/amber-fin-extract-2k (Apache-2.0), descrito por el autor como 100% sintetico y clean-room. El modelo fue entrenado sobre exactamente cuatro familias de documentos: bank_statement, carrier_invoice, commercial_receipt y freight_rate_confirmation. La cadena de esquema forma parte del prompt y debe mantenerse literal para que el conjunto de claves coincida. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion estructurada de documentos a JSON estricto, con un unico objeto de salida y sin texto en prosa.
- Representacion de importes monetarios como enteros en centavos (integer-cents), evitando decimales como cadenas.
- Manejo de cuatro esquemas fijos: extractos bancarios, facturas de transportista, recibos comerciales y confirmaciones de tarifas de transporte.
- Cuadre aritmetico interno de totales: opening + suma de transacciones = closing, linehaul + fuel + accesorios = total, suma de lineas = subtotal, subtotal + impuesto + propina = total.
- Generacion determinista cuando se usa decodificacion greedy (do_sample=False), segun el ejemplo de la model card.
- Formato conversacional compatible con plantilla de chat de Qwen2.5.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Conciliacion de cuentas a pagar: el modelo recibe el texto OCR de una factura de transportista y devuelve linehaul, fuel y accesorios en centavos enteros, lo que permite comparar contra el pedido de compra sin conversion de decimales.
- Auditoria de tarifas de transporte: a partir de confirmaciones de tarifa, extrae los importes por linea y permite verificar que la suma de lineas coincide con el subtotal antes de aprobar el pago.
- Procesamiento de extractos bancarios: convierte fragmentos ruidosos en un JSON con institucion, ultimos cuatro digitos de cuenta y transacciones, habilitando el cuadre opening + transacciones = closing de forma automatica.
- Gestion de gastos y recibos: extrae descripcion, cantidad, precio unitario y total de linea de recibos comerciales para alimentar sistemas de reembolso o contabilidad.
- Integracion en pipelines OCR existentes: al ser un modelo de 1.5B con version GGUF Q4_K_M de ~1.0 GB, puede desplegarse en la misma maquina que ejecuta el OCR y actuar como etapa de normalizacion a JSON.
- Generacion de datos de prueba y validacion de esquemas: el modelo puede usarse para comprobar que un esquema JSON dado produce salidas coherentes antes de integrarlo en produccion.
- Ejecucion local con Ollama: mediante `ollama run hf.co/heartandkarma/amber-fin-extract-1.5b-GGUF:Q4_K_M` se puede procesar documentacion sensible sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, sobre 250 documentos held-out con disenos (layout-disjoint) no vistos en entrenamiento:

| Modelo | JSON valido | Coincidencia exacta de documento | Cuadre en centavos | Field F1 |
|---|---|---|---|---|
| Qwen/Qwen2.5-1.5B-Instruct (base) | 99.6% | 36.0% | 42.0% | 0.8298 |
| amber-fin-extract-1.5b | 100.0% | 100.0% | 100.0% | 1.0000 |
| amber-fin-extract-1.5b Q4_K_M GGUF (muestra de 24 documentos) | 100.0% | 100.0% | 100.0% | 1.0000 |

Por familia de documento, el modelo ajustado declara una tasa de coincidencia exacta de 1.0 en bank_statement, carrier_invoice, commercial_receipt y freight_rate_confirmation. Los numeros completos estan en eval_metrics.json del repositorio.

Advertencia del propio autor: el benchmark es clean-room y layout-disjoint, pero los valores gold aparecen literalmente en cada documento y los cuatro esquemas son estrechos y fijos. Una puntuacion perfecta indica que el modelo copia los numeros correctos en las claves correctas bajo un diseno no visto; no implica un 100% en faxes reales con digitos danados, escritura manual, sellos o tablas de varias paginas. No se han encontrado evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.1 GB en bf16 (tamano del repo); ~1.0 GB para GGUF Q4_K_M y ~1.6 GB para GGUF Q8_0.
- GPU recomendadas: el autor indica que el entrenamiento se hizo en una NVIDIA L4; para inferencia cabe en cualquier GPU con al menos 4 GB de VRAM en bf16, o menos con cuantizacion GGUF.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares; tambien puede ejecutarse en CPU con llama.cpp/Ollama.
- Opciones de despliegue: transformers (AutoModelForCausalLM), Ollama (GGUF Q4_K_M y Q8_0), llama.cpp, text-generation-inference (el repo incluye el tag text-generation-inference y endpoints_compatible). No se menciona soporte explicito de vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amber-fin-extract-1.5b | 1.543.714.304 | 1024 tokens (entrenamiento) | Extraccion JSON de documentos financieros (4 esquemas) | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | No disponible en la informacion | Instrucciones generales | Apache-2.0 | Hugging Face |
| Otros modelos de extraccion financiera de ~1.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base muestra la mejora declarada por el autor: coincidencia exacta del 36.0% al 100.0% y Field F1 de 0.8298 a 1.0000 en el benchmark interno. No se dispone de datos de modelos alternativos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado con datos 100% sinteticos, el rendimiento puede degradarse frente a documentos reales.
- Riesgo de alucinacion: el benchmark mide copia de valores presentes en el documento; no se ha evaluado el comportamiento cuando faltan campos o el OCR es incompleto.
- Limitaciones de contexto e idioma: solo ingles y contexto de 1024 tokens, insuficiente para documentos largos o tablas de varias paginas.
- Esquemas restringidos: solo cuatro familias de documentos; fuera de ellas el comportamiento no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache-2.0, por lo que no se identifican restricciones adicionales.
- Caveat de produccion: el autor recomienda volver a ejecutar el cuadre aritmetico antes de publicar o contabilizar resultados; no confiar en la salida sin validacion.
- Los resultados del benchmark son autoinformados y no se han verificado de forma independiente.
- La model card incluye promociones de productos de pago (bundles de evaluacion, servidor MCP); no forman parte del modelo y no deben interpretarse como requisitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- GGUF quants: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b-GGUF
- Benchmark Arena (Space): https://huggingface.co/spaces/heartandkarma/amber-gguf-benchmark-arena
- Servidor MCP: https://amberprotocol.org/mcp
- Tienda de bundles de evaluacion: https://amberprotocol.org/store
