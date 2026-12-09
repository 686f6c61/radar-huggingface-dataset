# Coldstack/invoice-extract-v2-9b

## Resumen

`invoice-extract-v2-9b` es un adaptador LoRA en formato GGUF desarrollado por Coldstack para el modelo base Qwen/Qwen3.5-9B. Su funcion es transformar el modelo base en un extractor de facturas que devuelve campos verbatim en JSON estricto con esquema bloqueado, disenado para conciliacion contable determinista a nivel de centimo (Decimal). El adaptador pesa 64,5 MB, contiene 304 tensores con rango 16 y se distribuye bajo licencia Apache-2.0 con la etiqueta `commercial_safe: true`.

La relevancia del modelo radica en su enfoque de "cartucho" intercambiable (ColdCartridge): un adaptador pequeno que se acopla a un modelo base ya desplegado, sin necesidad de servir un modelo completo adicional. Segun la model card, funciona con `llama-server` por defecto sin prompt de sistema ni flags de razonamiento, y mantiene compatibilidad con el modo `--reasoning off`. El autor reporta un 92,5% de acierto en las siete puertas de validacion sobre 40 facturas comerciales no vistas en configuracion por defecto.

El modelo esta orientado exclusivamente al idioma ingles y a la extraccion estructurada de facturas, no a generacion general. Su valor esta en la reproducibilidad: salida JSON estricta, verificacion de checksum a nivel de centimo y ausencia de fugas de etiquetas think en las tres configuraciones evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, 304 tensores) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | 32.243.712 (adaptador; el modelo base Qwen3.5-9B no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de `llama-server`) |
| Tipos de cuantizacion | adaptador GGUF; el modelo base se usa en Q4_K_M en las evaluaciones |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (`commercial_safe: true`) |
| Formato de pesos | GGUF (adaptador `invoice-extract-v2-9b.adapter.gguf`, 64.508.320 bytes); bundle firmado `.cold.tar.gz` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 304 tensores que se aplica sobre Qwen/Qwen3.5-9B, fijado a un `base_sha256` concreto (`03b74727...`) para garantizar compatibilidad binaria. No se trata de un modelo completo, sino de un cartucho que modifica el comportamiento del modelo base para una tarea unica: extraccion verbatim de campos de facturas multiculumna en JSON con esquema bloqueado. El bundle incluye firma Ed25519 (`coldstack-blitz.pub`) y un escaneo de seguridad estatico que reporta `STATUS: CLEAN` con 0 hallazgos y metadatos eliminados.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. Si se documenta el conjunto de evaluacion: 40 facturas comerciales no vistas que incluyen descuentos, lineas mixtas con y sin impuesto, envio, retenciones y trampas de discrepancia matematica en el origen. El entrenamiento parece orientado a suprimir la verbosidad y las etiquetas think, dado que las tres configuraciones evaluadas reportan 0 fugas de etiquetas think y 0 LangLeak.

## Capacidades

- Extraccion verbatim de campos de facturas multiculumna en JSON con esquema bloqueado.
- Conciliacion decimal a nivel de centimo (penny checksum) para pipelines contables deterministas.
- Deteccion de trampas de discrepancia matematica en el documento de origen (7 de 8 resueltas en las tres configuraciones).
- Salida JSON estricta sin texto adicional (97,5% en modo por defecto, 100% en modo compatibilidad).
- Funcionamiento sin prompt de sistema ni flags de razonamiento en `llama-server` por defecto.
- Compatibilidad hacia atras con `--reasoning off`.
- Sin soporte de tool calling, agentes, vision, audio ni capacidades multilingues declaradas.
- Idioma unico: ingles.

## Casos de uso

- Conciliacion de facturas en pipelines contables: el modelo devuelve JSON con importes verbatim que se pasan directamente a `reconcile_invoice()` para verificacion exacta de centimos, lo que permite automatizar el cuadre sin intervencion manual.
- Procesamiento por lotes de facturas de proveedores: al ser un adaptador de 64,5 MB sobre un modelo base ya servido, se puede desplegar como cartucho intercambiable en un `llama-server` existente sin duplicar la infraestructura del modelo completo.
- Extraccion de lineas con impuestos mixtos y descuentos: el modelo esta evaluado especificamente sobre facturas con lineas gravables y no gravables, envio y retenciones, por lo que es adecuado para facturacion comercial compleja.
- Auditoria de discrepancias aritmeticas: las trampas de discrepancia matematica del documento de origen se detectan en 7 de 8 casos, util para marcar facturas que requieren revision humana antes de contabilizar.
- Integracion en sistemas ERP con salida determinista: con `temperature=0.0` la salida es reproducible, lo que encaja en pipelines que exigen el mismo JSON para la misma entrada.
- Verificacion de integridad en produccion: el bundle firmado con Ed25519 y el checksum SHA-256 permiten validar que el adaptador desplegado es el esperado antes de procesar documentos financieros.
- Extraccion en entornos con recursos limitados: el adaptador anade solo 64,5 MB sobre el modelo base cuantizado en Q4_K_M, lo que reduce el coste de almacenamiento frente a servir un modelo especializado completo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 40 facturas comerciales no vistas, modelo base Qwen3.5-9B en Q4_K_M y servidor `llama-server`:

| Modo de evaluacion | 7 puertas | Trampas discrepancia | JSON estricto | Matematica exacta | Checksum centimos | Fact-lock | Palabras de razonamiento |
|---|---:|---:|---:|---:|---:|---:|---:|
| Por defecto (`llama-server`, prompt de sistema vacio, t=0.0) | 37/40 (92,5%) | 7/8 | 97,5% | 95,0% | 95,0% | 95,0% | 0 (media 233 tok) |
| Por defecto UI (`llama-server`, prompt de sistema vacio, t=0.75) | 35/40 (87,5%) | 7/8 | 92,5% | 90,0% | 90,0% | 90,0% | 0 (media 222 tok) |
| Compatibilidad (`--reasoning off`, prompt de sistema, t=0.0) | 38/40 (95,0%) | 7/8 | 100,0% | 95,0% | 97,5% | 100,0% | 0 (media 231 tok) |

Las tres ejecuciones reportan 100% de cero LangLeak, 100% de cero copia del entrenamiento y 0/40 fugas de etiquetas think. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador anade 64,5 MB; el grueso corresponde al modelo base Qwen3.5-9B en Q4_K_M, cuyo peso exacto no se detalla en la informacion disponible.
- GPU recomendadas: no especificadas por el autor; el ejemplo de despliegue usa `llama-server` con contexto de 4096 tokens.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende del modelo base cuantizado en Q4_K_M.
- Opciones de despliegue: `llama-server` con `--lora` (ruta principal documentada) y la herramienta `cold-cartridge try` para prueba local en un comando.
- Latencia y throughput: no disponibles; la model card solo reporta longitud media de salida (222-233 tokens) y temperatura recomendada de 0.0 para pipelines deterministas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada. La comparacion cualitativa posible se limita al modelo base:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| invoice-extract-v2-9b (adaptador) | 32.243.712 (LoRA r16) | 4096 (ejemplo) | Extraccion de facturas JSON | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | Generacion general | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en una unica tarea: no es adecuado para generacion general, codigo, matematicas ni conversacion abierta.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La evaluacion se limita a 40 facturas; el 92,5-95% de acierto implica que entre 2 y 5 facturas de cada 40 fallan alguna puerta de validacion y requieren revision humana.
- La deteccion de trampas de discrepancia se queda en 7 de 8 incluso en el mejor modo, por lo que la validacion automatica no es completa.
- El adaptador esta fijado a un `base_sha256` concreto de Qwen3.5-9B; usar otra revision del modelo base puede romper la compatibilidad.
- No hay datos publicados sobre sesgos, tasa de alucinacion fuera del dominio de facturas ni comportamiento con documentos en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el autor la etiqueta como `commercial_safe: true` sin detallar condiciones adicionales en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/invoice-extract-v2-9b
- Homepage del autor: https://coldstack.dev
- Adaptador GGUF: https://huggingface.co/Coldstack/invoice-extract-v2-9b/resolve/main/invoice-extract-v2-9b.adapter.gguf
- Checksums: https://huggingface.co/Coldstack/invoice-extract-v2-9b/resolve/main/SHA256SUMS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
