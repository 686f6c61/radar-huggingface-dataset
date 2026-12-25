# mempellaenger/ConSciNER

## Resumen

ConSciNER es un modelo de extracción de entidades nombradas (NER) especializado en textos alemanes de conservación y restauración del patrimonio cultural. Lo desarrolla Lasse Mempel-Länger junto con Kristina Fischer y Leslie Pluntke en el Leibniz-Zentrum für Archäologie (LEIZA, Departamento de IT Científica) dentro del proyecto NFDI4Objects, financiado por la DFG (proyecto 501836407).

Técnicamente es un ajuste fino (fine-tuning) del modelo multilingüe de extracción estructurada `fastino/gliner2-multi-v1`, con 307.098.645 parámetros y pipeline de `token-classification` mediante la librería `gliner2`. El modelo resuelve la extracción de seis categorías de entidades específicas del dominio: `Behandlungsmethode` (método de tratamiento), `Restaurierungsmaterial` (material de restauración), `Werkzeug` (herramienta), `Restaurierungsobjekt` (objeto restaurado), `Objektmaterial` (material del objeto) y `Schadensphänomen` (fenómeno de daño).

Es relevante porque demuestra que un ajuste fino con datos enteramente sintéticos y anotados automáticamente por un LLM (Gemma 4 31B) sobre un GLiNER2 multilingüe puede casi duplicar el F1 de la línea base zero-shot (de 0,45 a 0,80 en F1 por palabras completas) sobre informes reales anotados a mano. Además, incluye exportaciones ONNX cuantizadas en int8 con el mismo rendimiento que la versión PyTorch, lo que permite ejecución en navegador vía la demo pública.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLiNER2 (token-classification / extracción de entidades estructurada), fine-tune de `fastino/gliner2-multi-v1` |
| Parámetros totales | 307.098.645 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX FP32 y ONNX int8 (8-bit weights) |
| Idiomas soportados | alemán (`de`) |
| Licencia | Apache-2.0 (archivos del modelo); datos de entrenamiento con CC BY 4.0 y CC0 1.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx` fp32 y `model_int8.onnx`) |
| Pipeline | token-classification |
| Librería | gliner2 |
| Etiquetas de entidades | Behandlungsmethode, Restaurierungsmaterial, Werkzeug, Restaurierungsobjekt, Objektmaterial, Schadensphänomen |
| Tamaño del repo | 2,8 GB |

## Arquitectura y entrenamiento

ConSciNER hereda la arquitectura de GLiNER2, un modelo de extracción de entidades basado en transformers ajustado por el autor sobre `fastino/gliner2-multi-v1` con el corpus de entrenamiento `mempellaenger/ConSciNER-training-data`. El modelo se usa a través de la librería `gliner2` con la API `GLiNER2.from_pretrained(...)` y `model.extract_entities(text, labels, threshold=0.5)`, lo que permite fijar el umbral de confianza por extracción.

El entrenamiento emplea 4.347 textos, ninguno anotado manualmente:
- 2.950 frases plantilla rellenadas con términos extraídos de vocabularios controlados del dominio (iDAI.world Thesaurus del DAI y el tesauro de conservación y restauración de LEIZA, ambos CC BY 4.0).
- 999 informes en texto libre generados por Gemma 4 31B a partir de términos muestreados de esos mismos vocabularios.
- 398 descripciones de objetos en alemán procedentes de Europeana (Museum of City History Leipzig y Salzburg Museum, CC0 1.0), anotadas automáticamente por Gemma 4 31B sobre textos sin modificar.

No consta el número de tokens de entrenamiento, la composición detallada de la mezcla ni si se aplicó RLHF o DPO.

## Capacidades

- Detección de entidades nombradas en alemán con seis etiquetas de dominio patrimonial y conservación.
- Extracción estructurada configurable: el conjunto de etiquetas se pasa en tiempo de inferencia y la umbral se ajusta manualmente (`threshold=0.5` en el ejemplo).
- Ejecución en navegador mediante las exportaciones ONNX cuantizadas int8, sin degradación apreciable de F1 frente a PyTorch.
- Compatible con la API de `gliner2` (librería Python oficial).
- No consta que el modelo proporcione generación de texto libre, código, matemáticas, tool calling, capacidades de agente ni multimodalidad.

## Casos de uso

- Digitalización de informes de restauración de museos: extraer automáticamente métodos de tratamiento, materiales y daños de actas de conservación en alemán para poblar bases de datos de colecciones sin introducción manual.
- Enriquecimiento de catálogos de Europeana: indexar descripciones de objetos alemanes y vincularlas a los tesauros DAI/LEIZA para búsqueda semántica en colecciones arqueológicas y museísticas.
- Control de calidad en laboratorio: detectar menciones de daños (`Schadensphänomen`) y herramientas empleadas en informes de restauración para trazabilidad de tratamientos sobre una pieza concreta.
- Integración en un visor web de archivo: usar `model_int8.onnx` desde el navegador para anotar textos pegados por conservadores sin enviar datos a un servidor (privacidad de informes internos).
- Extracción de metadatos para NFDI4Objects: normalizar entidades de conservación en repositorios de investigación del patrimonio cultural alemán y alimentar índices FAIR.
- Asistencia a revisores de inventario: resaltar en informes escaneados de Salzburg Museum o Leipzig menciones de objetos y materiales, reduciendo el tiempo de catalogación manual.

## Benchmarks y rendimiento

Evaluación sobre 36 informes de conservación anotados manualmente por LEIZA (F1 micro):

| Modelo | F1 (palabras completas) | F1 (spans exactos) |
|---|---|---|
| ConSciNER (PyTorch) | 0,80 | 0,68 |
| ConSciNER int8 ONNX | 0,80 | 0,68 |
| gliner2-multi-v1 (zero-shot) | 0,45 | 0,37 |

El ajuste incrementa el F1 por palabras completas de 0,45 a 0,80 (+0,35) y el F1 de spans exactos de 0,37 a 0,68 (+0,31) frente a la línea base sin ajustar. La cuantización int8 no registra pérdida de rendimiento.

No se han publicado resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K, ni comparaciones frente a otros modelos NER alemanes.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente. Con 307 M parámetros, la inferencia FP16 ronda aproximadamente 0,6-1 GB de pesos y entre 1 y 2 GB con overhead de activaciones; la versión ONNX int8 reduce el peso a la cuarta parte.
- El modelo cabe con holgura en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 o superiores; también puede ejecutarse en CPU y en navegador vía ONNX.
- GPU recomendadas para lotes grandes: cualquier GPU con >= 4 GB de VRAM; A100/H100 no son necesarias.
- Despliegue: `gliner2` (Python), ONNX Runtime (incluido WebAssembly para navegador), integración con frameworks ONNX estándar. No consta soporte oficial vía vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (palabras) en test LEIZA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConSciNER | 307.098.645 | no disponible | 0,80 | Apache-2.0 | Hugging Face + demo web |
| fastino/gliner2-multi-v1 | no disponible en esta ficha | no disponible | 0,45 (zero-shot) | no disponible | Hugging Face |
| Otros NER alemanes específicos de patrimonio | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa disponible es contra el propio modelo base en modo zero-shot; el resto de alternativas no está documentado en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sin anotación humana: las etiquetas provienen de plantillas, textos generados por Gemma 4 31B y anotaciones automáticas del mismo LLM, por lo que los errores sistemáticos del anotador pueden estar incorporados en el modelo.
- Sesgo a los vocabularios DAI/LEIZA y a los fondos Europeana utilizados: entidades fuera de esos tesoros o descripciones con jerga local pueden quedar sin detectar.
- Solo alemán (`de`); pese al origen multilingüe de GLiNER2, no consta calidad en otros idiomas.
- El modelo es un extractor de entidades, no un generador: no puede usarse para redactar informes ni para tareas de razonamiento general.
- El test de evaluación es pequeño (36 informes): las métricas tienen alta varianza y deben interpretarse con cautela.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento imponen CC BY 4.0 (iDAI.world, LEIZA) y CC0 1.0 (Europeana): al redistribuir el modelo conviene atribuir adecuadamente esas fuentes.
- Riesgo de alucinación de spans: como todo NER, puede producir etiquetas parciales o fusionar entidades; el ajuste de umbral (`threshold=0.5`) cambia significativamente la precisión y la cobertura.
- No hay información sobre contexto máximo; textos largos pueden truncarse sin aviso.

## Enlaces

- Modelo: https://huggingface.co/mempellaenger/ConSciNER
- Modelo base: https://huggingface.co/fastino/gliner2-multi-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/mempellaenger/ConSciNER-training-data
- Demo web: https://conservationdata.github.io/ConSciNER/
- Tesauro iDAI.world (DAI): http://thesauri.dainst.org/_fe65f286
- Tesauro de conservación y restauración (LEIZA): https://www.w3id.org/archlink/terms/conservationthesaurus
- Europeana: https://www.europeana.eu
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
