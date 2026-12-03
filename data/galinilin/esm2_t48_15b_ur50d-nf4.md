# galinilin/esm2_t48_15B_UR50D-nf4

## Resumen

ESM-2 15B en NF4 es una versión cuantizada a 4 bits del modelo de lenguaje de proteínas ESM-2 más grande publicado por Meta AI (Lin et al., *Science* 2023). El autor de la cuantización es galinilin, que aplica bitsandbytes NF4 a las capas lineales del checkpoint original `facebook/esm2_t48_15B_UR50D`, manteniendo la cabeza de masked-LM y la cabeza de contactos en precisión completa. El resultado reduce un checkpoint de aproximadamente 30 GB en fp16 a 8,0 GB, lo que permite cargarlo en una única GPU de 16 GB como una T4 de Colab.

El modelo resuelve el problema de acceso al mayor ESM-2 sin infraestructura de datacenter: conserva la utilidad de representación de proteínas (embeddings por proteína, predicción de propiedades, masked-residue prediction) con un coste medido prácticamente nulo frente a fp16. La arquitectura subyacente es un transformer ESM-2 de 48 capas con 15.129.100.258 parámetros totales, entrenado sobre secuencias de proteínas en el dataset UniRef50 (UR50D).

Es relevante ahora porque demuestra que la cuantización NF4 de bloques de 64 con cómputo en fp16 es viable en modelos biológicos de gran escala sin degradar la calidad de los embeddings, algo que hasta hace poco se asumía con reservas. La licencia MIT del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder, 48 capas), masked language model |
| Parametros totales | 15.129.100.258 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ESM-2 original admite secuencias de hasta 1024 residuos, dato no confirmado en la model card) |
| Tipos de cuantizacion | NF4 de 4 bits (bitsandbytes, bloques de 64, computo en fp16); cabeza masked-LM y cabeza de contactos en precision completa |
| Idiomas soportados | no aplica (secuencias de aminoacidos, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 8,6 GB; checkpoint cargado 8,0 GB) |

## Arquitectura y entrenamiento

El modelo base es ESM-2 (Evolutionary Scale Modeling 2), un transformer encoder de 48 capas con atención multi-cabeza estándar, entrenado por Meta AI con objetivos de masked language modeling sobre UniRef50 (UR50D). La innovación principal de la familia ESM-2 fue el escalado a 15B parámetros manteniendo la capacidad de generar representaciones de proteínas competitivas con métodos de predicción de estructura como AlphaFold en tareas de contactos. El checkpoint original se distribuye bajo licencia MIT.

Esta versión concreta no reentrena el modelo: cuantiza las capas lineales a NF4 (normal float 4 bits, bloques de 64) mediante bitsandbytes, con cómputo en fp16. Las cabezas de masked-LM y de contactos permanecen en precisión completa, lo que preserva la salida de predicción de residuos enmascarados. El autor reporta haber probado la carga con transformers 5.22 y bitsandbytes 0.50. No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO, ya que se trata de una cuantización post-entrenamiento.

## Capacidades

- Generación de embeddings por proteína a partir de la media de los hidden states (útil para regresión y clasificación de propiedades).
- Masked-residue prediction: predicción del aminoácido en posiciones enmascaradas de una secuencia.
- Predicción de contactos entre residuos mediante la cabeza de contactos en precisión completa.
- Representaciones para transferencia a tareas downstream de biología computacional.
- Inferencia en una sola GPU de 16 GB gracias a la cuantización NF4.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representación de proteínas, no un LLM conversacional.
- No soporta visión, audio ni texto en lenguaje natural.

## Casos de uso

- Predicción de propiedades de proteínas: el modelo genera embeddings medios por proteína que alimentan una regresión ridge; el autor valida este flujo en FLIP Meltome (temperatura de fusión) con Spearman 0,712, idéntico a fp16. Adecuado para investigación de estabilidad térmica.
- Anotación funcional de proteínas: usar los embeddings como features en clasificadores de familia o función, aprovechando que la cuantización no degrada la representación (coseno 0,994–0,995 frente a fp16).
- Predicción de contactos estructurales: la cabeza de contactos en precisión completa permite obtener mapas de contacto para plegamiento aproximado en un solo GPU de 16 GB.
- Docencia y prototipado en Colab: el checkpoint de 8,0 GB cabe en una T4 gratuita, lo que facilita cursos y experimentos sin clúster.
- Filtrado y priorización en pipelines de biología computacional: calcular embeddings de grandes librerías de secuencias en GPU consumer para clustering o detección de similitud.
- Masked-residue prediction para validación de secuencias: comprobar la coherencia de mutaciones o secuencias sintéticas comparando la predicción top-1 (98–100 % de acuerdo con fp16 en las tres proteínas probadas).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (medidos en Colab A100 frente a fp16):

| Tarea | fp16 | NF4 | Diferencia (IC 95 % emparejado) |
|---|---|---|---|
| FLIP Meltome, human_cell, Spearman (1.366 proteinas) | 0,712 [0,682; 0,741] | 0,712 [0,680; 0,740] | [−0,003; +0,001] |

| Metrica de fidelidad (ubiquitina, lisozima, tiorredoxina) | Valor |
|---|---|
| Coseno de embedding medio NF4 vs fp16 | 0,994–0,995 |
| Acuerdo top-1 en masked-residue prediction | 98–100 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a este modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,0 GB de memoria GPU tras la carga (checkpoint de 8,0 GB en disco; repo de 8,6 GB).
- GPU recomendadas: cualquier GPU CUDA con al menos 16 GB, como T4, RTX 4080/4090, A100, H100. El autor lo valida en una T4 de Colab.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB), RTX 4080 (16 GB) y T4 (16 GB). No cabe en GPUs de 8 GB.
- Requiere CUDA y bitsandbytes; no funciona en CPU según la model card (device_map a GPU).
- Opciones de despliegue: transformers con bitsandbytes; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el formato NF4 de bitsandbytes no es directamente compatible con llama.cpp).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| galinilin/esm2_t48_15B_UR50D-nf4 | 15,1B | no disponible | NF4 4 bits | MIT | Hugging Face |
| facebook/esm2_t48_15B_UR50D (fp16) | 15,1B | no disponible | fp16 (~30 GB) | MIT | Hugging Face |
| ESM-2 650M (facebook/esm2_t33_650M_UR50D) | 650M | no disponible | fp16/fp32 | MIT | Hugging Face |

La comparativa se limita a la familia ESM-2 porque no se dispone de datos de benchmarks de alternativas en la informacion proporcionada. La ventaja de esta versión es el menor requisito de VRAM (8,0 GB frente a ~30 GB en fp16) con calidad de embedding equivalente según las métricas del autor.

## Limitaciones y advertencias

- No evaluado para usos distintos de la representación de proteínas en investigación; el autor indica explícitamente que no es para uso clínico.
- Riesgo de alucinación en el sentido de predicciones de residuos o contactos no fiables fuera de la distribución de UniRef50; no se han medido tasas de error en secuencias atípicas.
- Sesgos potenciales derivados del dataset de entrenamiento UniRef50 (sobrerrepresentación de familias proteicas bien estudiadas).
- La cuantización NF4 puede degradar tareas no medidas por el autor; solo se validaron embeddings medios, masked-residue y Meltome.
- Requiere GPU CUDA; no hay soporte CPU documentado, lo que limita el despliegue en entornos sin GPU.
- El formato NF4 de bitsandbytes no es portable a motores como llama.cpp u Ollama, lo que restringe las opciones de serving.
- Licencia MIT permite uso comercial, pero el autor recomienda citar Lin et al. 2023 y no se han evaluado implicaciones regulatorias en entornos clínicos.
- Longitud de contexto no documentada en la model card; asumir el límite del ESM-2 original (1024 residuos) sin confirmación explícita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galinilin/esm2_t48_15B_UR50D-nf4
- Modelo base: https://huggingface.co/facebook/esm2_t48_15B_UR50D
- Paper ESM-2 (Lin et al., Science 2023): https://www.science.org/doi/10.1126/science.ade2574
- Repositorio ESM de Meta: https://github.com/facebookresearch/esm
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- FLIP Meltome benchmark: https://github.com/J-SNACKKB/FLIP
