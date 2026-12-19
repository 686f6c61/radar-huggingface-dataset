# nbsumit/orbisai-models

## Resumen

Orbis AI v0.1.0 es una colección de modelos ONNX desarrollados por nbsumit para [Orbis AI](https://orbisai.nbsumit.com), un entorno de trabajo GIS en lenguaje natural que se ejecuta íntegramente en el navegador. Los modelos no realizan cálculos geoespaciales: su función es planificar, es decir, leer la petición del usuario junto con los esquemas de herramientas recuperados y emitir llamadas `tool_call` en JSON para un catálogo de 100 herramientas GIS deterministas (contrato `v0.1.0`, definido en `tool_contract.json`). La geometría, el raster y el SQL los ejecuta código determinista de la aplicación.

El repositorio incluye dos niveles: Orbis GIS 4B v0.1.0 (estándar, basado en `Qwen/Qwen3-4B-Instruct-2507`) y Orbis GIS 0.6B v0.1.0 (lite, basado en `Qwen/Qwen3-0.6B`). Ambos se distribuyen en cuantización q4 y q4f16 para Transformers.js, con soporte de WebGPU (4B) o CPU/WASM (0.6B), y están pensados para funcionar sin conexión tras la primera descarga. El entrenamiento combina SFT sobre datos geoespaciales reales (Natural Earth, Copernicus DEM, Sentinel-2) y RL con recompensas verificables (GRPO).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3) |
| Parámetros totales | 4B (tier estándar) / 0.6B (tier lite) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q4, q4f16 (ONNX); bf16 en las evaluaciones de SFT y GRPO |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (Transformers.js); bf16 para evaluación |

## Arquitectura y entrenamiento

Los modelos parten de la familia Qwen3 (decoder-only transformer con atención estándar) y se especializan mediante un pipeline en dos fases. Primero, un ajuste supervisado (SFT) sobre vectores reales de Natural Earth gestionados con DuckDB-Spatial, rasters reales de Copernicus DEM GLO-30 y Sentinel-2 L2A, datos de text-to-SQL (`gretelai/synthetic_text_to_sql`) y conversaciones GIS sintéticas de varios pasos. Después, un entrenamiento con GRPO y recompensas verificables que penalizan o premian el formato de las llamadas a herramienta, la validez del esquema JSON, la exactitud de los identificadores de capa, el paso de `EXPLAIN` en DuckDB en vivo, la seguridad de CRS y la negativa honesta ante herramientas o datos inexistentes.

Una innovación destacable es el diseño "solo planificador": el modelo no inventa geometrías ni resultados, sino que selecciona y parametriza herramientas deterministas, y declara explícitamente cuándo falta una herramienta o un conjunto de datos. El repositorio fija cada versión en su propia rama (`orbis-4b-v0.1.0`, `orbis-0.6b-v0.1.0`) y la aplicación lee `manifest.json` en `main` para descargar un único tier según el dispositivo.

## Capacidades

- Generación de llamadas a herramienta en formato `tool_call` JSON para 100 herramientas GIS deterministas.
- Selección exacta de herramienta y parametrización conforme a esquema JSON (incluidos identificadores de capa).
- Planificación multi-paso: encadena varias llamadas para resolver peticiones compuestas.
- Generación de SQL para DuckDB (validable con `EXPLAIN`).
- Negativa honesta cuando falta una herramienta o un conjunto de datos, en lugar de inventar.
- Modo de razonamiento desactivado: el modelo responde sin etiquetas think (0,0 % de fuga).
- Ejecución offline en navegador mediante Transformers.js, WebGPU (tier 4B) o WASM/CPU (tier 0.6B).
- Capacidades multilingües limitadas al inglés.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Planificación de operaciones GIS en el navegador: el modelo recibe la petición del usuario y los esquemas de herramientas y devuelve llamadas `tool_call` que la aplicación ejecuta con código determinista; es adecuado porque separa la planificación del cálculo y evita alucinaciones geométricas.
- Consultas SQL sobre capas vectoriales: el modelo genera sentencias DuckDB-Spatial que se validan con `EXPLAIN` antes de ejecutarse, lo que permite un bucle de corrección automática en la aplicación.
- Análisis de rasters Copernicus DEM y Sentinel-2: el modelo selecciona las herramientas de recorte, reproyección o estadísticas y pasa los identificadores de capa correctos, con una tasa de acierto del 100 % en la evaluación de argumentos de capa en ONNX int4.
- Asistentes de escritorio offline para trabajo de campo: el tier 0.6B funciona con 4 GB de RAM y sin WebGPU, lo que permite desplegarlo en portátiles modestos o entornos sin conexión.
- Integración en pipelines de automatización geoespacial: las llamadas JSON estructuradas pueden encadenarse en flujos multi-paso (carga de capa, filtro, reproyección, exportación) sin intervención humana.
- Formación y demostraciones interactivas: al ejecutarse en el navegador y no requerir backend, sirve para enseñar flujos GIS en lenguaje natural en entornos educativos.
- Validación de contratos de herramientas: el modelo actúa como generador de casos de prueba para el contrato `v0.1.0` al emitir llamadas conformes al esquema.

## Benchmarks y rendimiento

Evaluación sobre 1529 casos reservados (ciudades, países, regiones de raster y herramientas no vistas).

### orbis-4b-v0.1.0

| Métrica | SFT (bf16) | SFT + GRPO (bf16) | ONNX en navegador (int4) |
|---|---:|---:|---:|
| Formato `tool_call` válido | 100,0 % | 100,0 % | 100,0 % |
| Selección exacta de herramienta | 99,8 % | 99,8 % | 100,0 % |
| F1 de selección de herramienta | 99,8 % | 99,8 % | 100,0 % |
| Argumentos válidos según esquema JSON | 100,0 % | 100,0 % | 100,0 % |
| Argumentos correctos de layer-id | 99,8 % | 99,8 % | 100,0 % |
| Llama a herramienta cuando es necesaria | 100,0 % | 100,0 % | 100,0 % |
| Negativa honesta (herramienta o dato ausente) | 100,0 % | 100,0 % | 100,0 % |
| SQL DuckDB en vivo pasa EXPLAIN | 81,0 % | 81,0 % | 0,0 % |
| Fuga de etiquetas think (menor es mejor) | 0,0 % | 0,0 % | 0,0 % |

### orbis-0.6b-v0.1.0

| Métrica | SFT (bf16) | SFT + GRPO (bf16) | ONNX en navegador (int4) |
|---|---:|---:|---:|
| Formato `tool_call` válido | 100,0 % | 100,0 % | 100,0 % |
| Selección exacta de herramienta | 99,5 % | 99,5 % | 100,0 % |
| F1 de selección de herramienta | 99,5 % | 99,5 % | 100,0 % |
| Argumentos válidos según esquema JSON | 99,8 % | 99,9 % | 100,0 % |
| Argumentos correctos de layer-id | 99,5 % | 99,5 % | 100,0 % |
| Llama a herramienta cuando es necesaria | 100,0 % | 100,0 % | 100,0 % |
| Negativa honesta (herramienta o dato ausente) | 100,0 % | 100,0 % | 100,0 % |
| SQL DuckDB en vivo pasa EXPLAIN | 80,2 % | 80,2 % | 0,0 % |
| Fuga de etiquetas think (menor es mejor) | 0,0 % | 0,0 % | 0,0 % |

Nota: la métrica de SQL DuckDB en vivo cae al 0,0 % en la versión ONNX int4, lo que indica que la validación de SQL no forma parte del flujo evaluado en el navegador o que la cuantización degrada esa capacidad.

## Requisitos de hardware

- VRAM/RAM estimada: 4B q4 = 3899 MB; 4B q4f16 = 2940 MB; 0.6B q4 = 966 MB; 0.6B q4f16 = 637 MB (según la model card).
- RAM mínima indicada: 8 GB para el tier 4B; 4 GB para el tier 0.6B.
- GPU: el tier 4B requiere WebGPU; el tier 0.6B puede ejecutarse en CPU/WASM sin WebGPU.
- Compatibilidad con GPU de consumo: no se especifican modelos concretos; el requisito es WebGPU y soporte de `shader-f16` para q4f16.
- Despliegue: Transformers.js (`@huggingface/transformers`) en navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño total del repositorio: 8,8 GB (incluye ambos tiers y revisiones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orbis GIS 4B v0.1.0 | 4B | No disponible | Planificador GIS con tool calling | Apache-2.0 | Hugging Face (ONNX) |
| Orbis GIS 0.6B v0.1.0 | 0.6B | No disponible | Planificador GIS con tool calling | Apache-2.0 | Hugging Face (ONNX) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Modelo generalista de instrucciones | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0.6B | No disponible | Modelo generalista de instrucciones | Apache-2.0 | Hugging Face |

Los dos tiers de Orbis AI comparten base con Qwen3 y heredan su licencia Apache-2.0, pero se especializan en un contrato de herramientas GIS concreto; no se han publicado comparativas frente a otros planificadores de herramientas geoespaciales.

## Limitaciones y advertencias

- El modelo solo planifica: no ejecuta geometría, raster ni SQL, y no debe usarse para responder preguntas geoespaciales sin el motor determinista de la aplicación.
- El catálogo de herramientas está fijado al contrato `v0.1.0` (100 herramientas); fuera de ese contrato la selección no está garantizada.
- La validación de SQL en vivo con `EXPLAIN` cae al 0,0 % en ONNX int4, por lo que el uso de generación SQL en navegador requiere verificación externa.
- Idioma limitado al inglés; no se declaran capacidades multilingües.
- La cuantización int4 puede degradar capacidades no medidas en los benchmarks publicados.
- Riesgo de alucinación en argumentos no cubiertos por el esquema; el modelo está entrenado para negarse cuando falta una herramienta o un dato, pero no hay garantía fuera de la distribución evaluada.
- Sesgos: no se documentan sesgos específicos; al derivar de Qwen3 puede heredar los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen Copernicus DEM y Sentinel-2 bajo licencia Copernicus, cuyos términos deben respetarse.
- El repositorio ocupa 8,8 GB y la primera descarga en navegador puede ser costosa en conexiones lentas.

## Enlaces

- [Hugging Face: nbsumit/orbisai-models](https://huggingface.co/nbsumit/orbisai-models)
- [Aplicación Orbis AI](https://orbisai.nbsumit.com)
- [Modelo base Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Modelo base Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
- [Transformers.js](https://huggingface.co/docs/transformers.js)
- [Natural Earth](https://www.naturalearthdata.com/)
- [Copernicus DEM](https://dataspace.copernicus.eu/)
- [gretelai/synthetic_text_to_sql](https://huggingface.co/datasets/gretelai/synthetic_text_to_sql)
