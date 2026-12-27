# Lemonbuds/Muse-Glimmer-1.5-30B-INT4-CPU-LLMs

## Resumen

Muse Glimmer 1.5 30B INT4 CPU-LLMs es una ficha de despliegue publicada por Lemonbuds que no contiene pesos, sino las instrucciones y el código de un motor (CPU-LLMs) para ejecutar en CPU los pesos INT4 de Muse Glimmer 1.5 30B desarrollado por Meta, junto con su drafter de decodificación especulativa. El modelo base es un generador de texto de 30.000 millones de parámetros en versión cuantizada a 4 bits (INT4) que ocupa unos 13,6 GB en memoria y soporta una ventana de contexto de 131.072 tokens.

El problema que resuelve la propuesta es la inferencia sin GPU: el motor está optimizado para leer los pesos desde memoria RAM con kernels para AVX-512 (incluido VBMI y AMX), AVX2 y Apple Silicon, de modo que el coste de una pasada se acerca al ancho de banda de memoria. En un Xeon con AMX, 4 núcleos virtuales y 16 GB de RAM reporta 13,2 tokens/s con decodificación greedy, 10,7 tokens/s con muestreo y 10,2 tokens/s tras 127.377 tokens de contexto, además de 52,4 tokens/s agregados con 32 peticiones concurrentes.

Es relevante porque demuestra que un modelo de 30B en 4 bits puede ser usable en hardware de servidor sin acelerador gráfico gracias a la decodificación especulativa con drafter propio de Meta, si bien el repositorio tiene 0 descargas y 0 likes en Hugging Face y procede de un autor individual, no de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only (no se detalla en la informacion disponible) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | INT4 (pesos originales de Meta); tambien referenciada una version 3-bit de Lemon Zest/Lemon Drop como alternativa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 para el motor; Apache 2.0 con uso sujeto a la politica de uso de Meta para el modelo |
| Formato de pesos | Pesos INT4 propietarios de Meta, descargados y reordenados por el motor; no se distribuyen GGUF ni safetensors en esta ficha (17 GB descargados) |

## Arquitectura y entrenamiento

La ficha describe el modelo base como Muse Glimmer 1.5 30B, propiedad de Meta, en su variante oficial INT4; esta página no modifica ni recuantiza los pesos, solo los ordena según las necesidades del motor CPU-LLMs. El modelo utiliza un drafter propio de Meta para decodificación especulativa en árbol: el drafter propone un conjunto de candidatos y el modelo grande los verifica en una sola pasada, lo que permite generar aproximadamente cinco tokens por pasada frente a un único token. Con decodificación greedy, el texto resultante no depende de los candidatos propuestos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo etapas de RLHF o DPO en la model card proporcionada. Tampoco se detalla el tipo exacto de atención o si emplea mecanismos híbridos. El motor soporta contexto largo (131.072 tokens) y, cuando los pesos y el contexto no caben simultáneamente en 16 GB, recurre a paginación desde disco (1,2 GB leídos por pasada en el caso documentado; con 24 GB no hay paginación).

## Capacidades

- Generación de texto en inglés con calidad equiparable a la del modelo INT4 de Meta (no se modifica la cuantización).
- Razonamiento y resolución de problemas tipo matemático (referencia externa: AIME 2026 80,0% según un tercero).
- Generación de código (referencia externa: HumanEval+ 92,7% y LiveCodeBench v6 66,9%).
- Contexto largo de hasta 131.072 tokens; en pruebas del motor, 18 de 19 tareas verificables correctas tras 127.377 tokens y 26 de 26 preguntas sobre el documento.
- Decodificación especulativa con drafter, incluida en el flujo de inferencia.
- Ejecución en CPU sin GPU, con soporte multibras y concurrencia (32 peticiones simultáneas reportadas).
- Capacidades de tool calling, function calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con hasta 131.072 tokens de contexto, por lo que puede arrastrar el historial completo de un cliente o documentación interna sin truncar; el motor concurrente (52,4 tokens/s agregados con 32 peticiones) permite atender varios usuarios por máquina.
- Asistente de código en CI/CD: la ficha reporta 92,7% en HumanEval+ y 66,9% en LiveCodeBench v6 (datos citados de un tercero); el motor puede integrarse en scripts de revisión o generación de tests en servidores sin GPU.
- Procesado de documentos extensos: resumen y preguntas sobre contratos, informes o código en contextos de más de 100.000 tokens, caso validado con 26/26 preguntas correctas sobre el documento.
- Despliegue en entornos restringidos sin acelerador gráfico: estaciones de trabajo x86 con AVX-512 o Apple Silicon con 24 GB de RAM, donde un modelo de 30B INT4 de 13,6 GB resulta viable solo con CPU.
- Evaluación de modelos en investigación: el motor permite reproducir resultados de 4-bit en CPU y comparar divergencia KL frente al original de 16 bits (67,8 en texto, 40,5 en respuestas).
- Servicio batch y transcripción generativa: el alto throughput agregado con peticiones concurrentes hace viable generar cientos de textos cortos en un servidor sin GPU.
- Prototipado y demos locales: un único comando descarga el modelo y abre una conversación de hasta 131.072 tokens, útil para validar prompt engineering sin infraestructura.

## Benchmarks y rendimiento

Rendimiento del motor (tokens/s, un usuario, 4 núcleos virtuales de Xeon con AMX, 16 GB):

| Escenario | Este motor | llama.cpp en la misma máquina |
|---|---:|---:|
| 40 tareas variadas, siempre la palabra más probable (incluye prompts) | 13,2 | no cabe en memoria |
| Las mismas tareas, con muestreo | 10,7 | no medido |
| 40 tareas tras 127.377 tokens de contexto | 10,2 | no medido |
| 32 peticiones simultáneas, prompts cortos | 52,4 | no medido |

Comparativa en 3 bits (Lemon Drop) frente a llama.cpp: 15,5 tokens/s frente a 2,06 tokens/s en diez prompts de código con drafter.

Calidad reportada por el motor:

| Metrica | Valor |
|---|---|
| Tareas verificables con prompts cortos | 17 de 19 correctas (las otras 2 alcanzaron el límite de 768 tokens) |
| Tareas tras 127.377 tokens de contexto | 18 de 19 correctas; 26 de 26 preguntas sobre el documento |
| Divergencia KL frente al original de 16 bits (x1000) | 67,8 en texto; 40,5 en respuestas del modelo |
| Divergencia KL en 60 conversaciones públicas | 71,0 (frente a 94,8 de Lemon Drop) |

Benchmarks del modelo citados de un tercero (versión INT4 publicada por otro desarrollador, con razonamiento bajo):

| Benchmark | Resultado |
|---|---|
| HumanEval+ | 92,7% |
| AIME 2026 | 80,0% |
| LiveCodeBench v6 | 66,9% |

## Requisitos de hardware

- Memoria RAM: 24 GB recomendados para pesos INT4 (13,6 GB) y contexto largo; 16 GB funcionan con paginación desde disco (1,2 GB leídos por pasada en contexto largo); 17 GB de disco para la descarga.
- GPU: no se requiere; el motor es de CPU. No se reportan GPU recomendadas.
- Consumer GPU: no aplica; el caso de uso es CPU.
- Procesadores soportados: x86 con AVX-512 VBMI (Intel desde Ice Lake, AMD desde Zen 4), AVX-512, AVX2, y Apple Silicon. En Apple M1 Max de 32 GB se reportan ~14 tokens/s en código y 6-8 tokens/s en prosa, bajando a 1-3 tokens/s bajo presión de memoria de macOS. No se midió ningún procesador de escritorio.
- Opciones de despliegue: motor CPU-LLMs del autor (C++ y script de setup en Python); llama.cpp se usa como referencia comparativa pero la ficha indica que el archivo INT4 de 15,7 GB no cabe en la máquina de prueba de 14,3 GB.
- Latencia y throughput: ver tabla de benchmarks del motor; cifras para 32 peticiones simultáneas y para contexto largo.
- Alternativas de menor tamaño: Lemon Zest 30B 3-bit (x86 con AVX-512 VBMI) y Lemon Drop 30B 3-bit (otros procesadores), con pesos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---:|---|---|---|
| Muse Glimmer 1.5 30B INT4 con motor CPU-LLMs | 30B | 131.072 | INT4 | Apache 2.0 + política de uso de Meta | Motor de CPU; 13,2 tokens/s en Xeon con AMX |
| Muse Glimmer 1.5 30B INT4 (pesos originales de Meta) | 30B | 131.072 | INT4 | Apache 2.0 + política de uso de Meta | Mismos pesos que consume este motor |
| Lemon Zest 30B 3-bit | 30B | no disponible | 3-bit | Apache 2.0 (según ficha enlazada) | Alternativa 3-bit para x86 con VBMI; pesos incluidos |
| Lemon Drop 30B 3-bit | 30B | no disponible | 3-bit | Apache 2.0 (según ficha enlazada) | Alternativa 3-bit para otros procesadores; 15,5 tokens/s en código |

No se dispone en la información proporcionada de comparativas con modelos de otros proveedores del mismo tamaño.

## Limitaciones y advertencias

- Esta ficha no contiene pesos; requiere descargar 17 GB desde Meta mediante el script de setup. No es un paquete autocontenido.
- Meta no ha creado ni aprobado el motor; se trata de una implementación de un desarrollador individual, con 0 descargas y 0 likes en el momento de redactar la ficha, por lo que el soporte y mantenimiento no están garantizados.
- Licencia dual: el motor es Apache 2.0, pero el modelo se sujeta a la política de uso de Meta, con posibles restricciones para casos de uso concretos.
- El modelo está orientado a inglés; no se declaran capacidades multilingües más allá de `en`.
- No se dispone de información sobre sesgos del modelo, tasa de alucinación ni evaluación de seguridad en la documentación aportada.
- Con 16 GB de RAM y contextos muy largos no caben pesos y contexto simultáneamente: se produce paginación desde disco (1,2 GB por pasada) que degrada la latencia; se recomienda 24 GB.
- La máquina compartida puede ser hasta un tercio más lenta durante el día; las cifras de throughput son sensibles a carga y a la arquitectura del procesador.
- La evaluación de calidad del motor se basa en 19 tareas propias y no sustituye a una evaluación independiente; los benchmarks de HumanEval+, AIME 2026 y LiveCodeBench v6 provienen de un tercero para otra versión INT4.
- No se reportan mediciones en procesadores de escritorio ni en llama.cpp con pesos de 4 bits en la máquina de prueba, por lo que la comparativa con otras palancas de inferencia es parcial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/Muse-Glimmer-1.5-30B-INT4-CPU-LLMs
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Motor CPU-LLMs (GitHub): https://github.com/Lemonbuds/CPU-llms
- Documentación del motor Glimmer: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer
- Referencia de procesadores Apple: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/processors/apple.md
- Resultados completos: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Logs brutos de ejecuciones: https://github.com/Lemonbuds/CPU-llms/tree/main/results/runs
- Dataset de benchmarks: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Lemon Zest 30B 3-bit: https://huggingface.co/Lemonbuds/Lemon-Zest-30B-3bit
- Lemon Drop 30B 3-bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Versión INT4 de un tercero (benchmarks citados): https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
