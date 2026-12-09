# AverruncusAI/prometheon-proof-001

## Resumen

Prometheon Proof Model 001 es un modelo de lenguaje decoder-only de 336,128,000 parámetros entrenado desde cero por Prometheon SI (American Business Capital Group, Inc.). Se trata de un modelo base, no de un asistente ajustado por instrucciones: el autor lo presenta explícitamente como una prueba de concepto que demuestra la cadena completa de entrenamiento (tokenizador propio, corpus propio, inicialización aleatoria y entrenamiento completo) sin reutilizar pesos de terceros.

La arquitectura es un transformer decoder-only convencional de 24 capas, dimensión de modelo 1024, 16 cabezas de atención y una ventana de contexto de 1024 tokens. Incorpora embeddings de token y de posición aprendidos, con la cabeza de salida atada a los embeddings de token. El tokenizador es un BPE propio con vocabulario de exactamente 32.000 tokens.

El entrenamiento consumió 1.199.996.928 tokens en 73.242 pasos, repartidos entre una RTX 5070 Ti (primeros 13.500 pasos) y una H100 PCIe en RunPod (hasta el paso final). La pérdida de evaluación final fue de 1,0419. El modelo se distribuye en bf16 como exportación solo de pesos del checkpoint final, con licencia no especificada en la model card. Es relevante como referencia de entrenamiento reproducible y de bajo coste (26,02 dólares de gasto total en RunPod), más que como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, d_model 1024, 16 cabezas de atencion) |
| Parametros totales | 336.128.000 (verificado por conteo tras carga) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (el corpus es propio y no se detalla su composicion linguistica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, exportacion solo de pesos) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estandar con 24 capas, d_model de 1024 y 16 cabezas de atencion, con embeddings de token y de posicion aprendidos. La cabeza de salida esta atada a los embeddings de token, de modo que `head.weight` no se almacena y se re-ata al cargar mediante `generate.py`. La inicializacion fue aleatoria con semilla 1337, sin pesos preentrenados de terceros.

El entrenamiento uso AdamW con tasa de aprendizaje 3e-4, calentamiento de 100 pasos y decaimiento coseno hasta 3e-5, con autocast en bf16 y entrenamiento de parametros completos. El corpus, denominado archive-batch-001, consta de 113.183 filas y 65.758.534 bytes, con componentes como Dictionary (80.283 entradas), Agents of History (18.949), Knowledge Database (13.040), Encyclopedia (600), referencias AOH v2.00 (235) y Human Profiles (76). Se procesaron 1.199.996.928 tokens en 73.242 pasos de 16.384 tokens. La perdida de evaluacion evoluciono de 10,5940 en el paso 0 a 1,9084 en el paso 250, 1,0382 en el paso 13.500 y 1,0419 al final. El tramo en H100 se ejecuto a unas 9.070 pasos por hora (unos 41.300 tokens por segundo).

## Capacidades

- Generacion de texto autoregresiva en modo base: completa secuencias a partir de un prefijo, con estilo y vocabulario derivados del corpus de entrenamiento.
- No dispone de ajuste por instrucciones ni de alineamiento RLHF/DPO: no sigue ordenes ni mantiene formato de asistente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el corpus no detalla su composicion por idioma.
- Capacidades especiales (vision, audio, modo thinking, decodificacion especulativa): no disponibles.
- Modelo de completado de texto con ventana de contexto limitada a 1024 tokens.

## Casos de uso

- Reproduccion del pipeline de entrenamiento: el paquete incluye `train_proof.py`, `prep.py` y `run_config.json`, lo que permite reejecutar el entrenamiento completo y verificar la cadena desde la tokenizacion hasta la exportacion de pesos.
- Verificacion de integridad de artefactos: los hashes SHA-256 de cada fichero y el informe cuantificado permiten auditar que los pesos corresponden exactamente al checkpoint final.
- Estudio de tokenizadores BPE propios: el `tokenizer.json` de vocabulario 32.000 sirve como referencia para analizar decisiones de tokenizacion en corpus pequenos.
- Experimentos academicos de escalado y curvas de perdida: la traza de evaluacion (paso 0, 250, 13.500 y final) es util para comparar dinamicas de convergencia en modelos de unos 336 millones de parametros.
- Pruebas de infraestructura de inferencia en hardware de consumo: al ocupar unos 0,67 GB en bf16, puede ejecutarse en una GPU consumer o en CPU para validar pipelines de carga y generacion.
- Docencia sobre modelos base frente a asistentes: sirve para demostrar por que un modelo sin ajuste por instrucciones produce texto fluido pero no responde a ordenes.
- Benchmark de referencia para modelos desde cero de bajo coste: el gasto documentado de 26,02 dólares en RunPod permite comparar costes de entrenamiento en configuraciones similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de evaluacion: 10,5940 en el paso 0, 1,9084 en el paso 250, 1,0382 en el paso 13.500 y 1,0419 al final. No se ofrecen resultados de MMLU, HumanEval, GSM8K ni de ninguna otra prueba estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,67 GB para los pesos en bf16 (672.284.192 bytes), mas overhead de activaciones y contexto; en fp32 en CPU, alrededor de 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16; el autor entreno parte del modelo en una RTX 5070 Ti y el resto en una H100 PCIe, pero para inferencia no se requiere hardware de datacenter.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el paquete incluye `generate.py` basado en `torch`, `safetensors` y `tokenizers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; el autor reporta unas 41.300 tokens por segundo durante el entrenamiento en H100, dato no trasladable a generacion.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos, y las diferencias de tokenizador, corpus y contexto hacen arriesgada cualquier comparacion directa con modelos publicos de tamano similar sin datos de evaluacion comunes.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como asistente conversacional ni para tareas que requieran seguir ordenes o formatos.
- Ventana de contexto muy limitada (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Perdida de evaluacion final de 1,0419, con un repunte respecto al minimo intermedio de 1,0382, lo que sugiere un posible sobreajuste leve al corpus.
- Corpus de entrenamiento pequeno (unos 1.200 millones de tokens) y de composicion especifica, con riesgo alto de alucinacion y de reflejar sesgos del material de origen.
- Licencia no especificada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (si el corpus es mayoritariamente ingles) es incierto.
- Sin soporte documentado de cuantizacion, tool calling ni integracion con frameworks de serving; el unico script de inferencia es `generate.py`.
- El modelo se presenta como prueba de concepto; no hay evidencia de uso en produccion ni de evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AverruncusAI/prometheon-proof-001
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
