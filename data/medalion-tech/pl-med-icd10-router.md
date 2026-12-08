# medalion-tech/pl-med-icd10-router

## Resumen

pl-med-icd10-router es un bi-encoder de recuperación (retrieval) especializado en codificación clínica en polaco, desarrollado por medalion-tech. Su función es mapear una frase diagnóstica libre (por ejemplo, "cukrzyca typu 2 z nefropatią") al código ICD-10-PL correspondiente dentro de un vocabulario de 10 428 códigos facturables. El modelo parte de OPI-PIB/pl-ModernBERT-large (474 millones de parámetros) y se distribuye bajo licencia Apache 2.0, con exportación ONNX cuantizada para CPU.

La relevancia del modelo está en eliminar la necesidad de un reranker separado o de reglas regex manuales: un único bi-encoder con similitud coseno resuelve la tarea de routing, y además incorpora un modo híbrido que combina osaduras densas (peso 0,85) con TF-IDF de n-gramas de caracteres (peso 0,15). Soporta vectores Matryoshka (1024/512/256 dimensiones), lo que permite reducir el coste de memoria e índice sin reentrenar.

En evaluación sobre frases sintéticas de atención primaria y ambulatoria (POZ/AOS), alcanza un Acc@1 del 88,6% y un Recall@5 del 97,7% en modo híbrido, con una latencia de 43 ms por consulta en CPU a 4 hilos (35 ms a 8 hilos). El modelo está pensado como primer paso de un pipeline de sugerencia de códigos que requiere validación humana, no como sistema de facturación autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional), bi-encoder con similitud coseno |
| Parametros totales | 474 539 008 (474 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX W8A32 (exportacion CPU); pesos safetensors en fp32/bf16 |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (W8A32) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder construido sobre OPI-PIB/pl-ModernBERT-large, un encoder transformer de 474 millones de parámetros adaptado al polaco. La arquitectura ModernBERT emplea atención bidireccional con soporte para secuencias largas y rotación posicional (RoPE), aunque la longitud de contexto efectiva del router no se detalla en la información disponible. El entrenamiento se orientó a la tarea de recuperación código-frase: se generan osaduras normalizadas L2 para la consulta y para cada descripción de código ICD-10-PL, y el ranking se obtiene por producto escalar (similitud coseno).

El autor indica que los conjuntos de evaluación se generaron con un modelo lingüístico distinto al usado en entrenamiento (Muse-Glimmer-30B) y que las categorías de 3 caracteres no vistas se excluyeron por completo de los ejemplos positivos y de la mina de negativos duros durante el entrenamiento, lo que permite medir generalización a códigos no vistos. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación técnica destacable es el soporte Matryoshka: los vectores de 1024 dimensiones pueden truncarse a 512 o 256 y renormalizarse con pérdida mínima de calidad, lo que facilita índices más pequeños en producción.

## Capacidades

- Generación de osaduras de frases diagnósticas en polaco para recuperación sobre un vocabulario cerrado de 10 428 códigos ICD-10-PL.
- Ranking de candidatos por similitud coseno, con modos dense (solo osaduras) e híbrido (osaduras 0,85 + TF-IDF char_wb 0,15).
- Soporte de vectores Matryoshka en 1024, 512 y 256 dimensiones con renormalización L2.
- Router ONNX W8A32 para CPU con backend onnxruntime, tokenizers, numpy, scipy y scikit-learn.
- Filtrado y advertencia por metadatos de sexo y edad (por ejemplo, códigos de próstata en paciente femenina o ictericia neonatal en adulto).
- Adición de nuevos códigos al índice en caliente mediante router.add() y persistencia con save_index(), sin reentrenar.
- Codificación de una frase diagnóstica individual, no de notas clínicas completas.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito; es un modelo de extracción de características.

## Casos de uso

- Sugerencia de código en sistemas HIS de atención primaria: el modelo recibe la frase diagnóstica introducida por el médico y devuelve los 5 códigos candidatos ordenados, que el profesional confirma o corrige antes de guardar. El Recall@5 del 97,7% en frases POZ/AOS hace viable este flujo con revisión humana.
- Formularios de facturación y liquidación: integrado como endpoint de sugerencia previo al cierre de la visita, reduce el tiempo de búsqueda manual en el catálogo de 10 428 códigos y deja la validación final al codificador médico.
- Primer etapa de un pipeline de retrieval con reranker opcional: el router actúa como filtro de candidatos (top-20) y un modelo posterior, o una regla de negocio, refina la elección en entornos con requisitos de auditoría.
- Despliegue en CPU sin GPU: gracias a la exportación ONNX W8A32 y a los 43 ms por consulta a 4 hilos, puede ejecutarse en servidores modestos de clínica o en el propio puesto de trabajo, sin infraestructura de aceleradores.
- Indexación con memoria reducida: usando Matryoshka a 256 dimensiones se mantiene el Acc@1 del 88,6% en el conjunto principal, lo que permite índices más pequeños para entornos con RAM limitada o búsquedas a gran escala.
- Gestión de catálogos cambiantes: cuando se publica una nueva versión del diccionario ICD-10-PL, router.add() incorpora códigos nuevos y save_index() persiste el índice sin reentrenar el encoder.
- Control de coherencia demográfica: el filtrado por sexo y edad permite avisar de combinaciones improbables (código de próstata en paciente mujer, ictericia neonatal en adulto) antes de la validación final.

## Benchmarks y rendimiento

Evaluación sobre exportación ONNX W8A32 (CPU) con el diccionario completo de 10 428 códigos, sobre frases sintéticas generadas por Muse-Glimmer-30B (modelo distinto al de entrenamiento).

| Zbiot testowy | Modo | n | Acc@1 (IC 95%) | Recall@3 | Recall@5 (IC 95%) | Recall@20 | MRR@20 |
|---|---|---:|---:|---:|---:|---:|---:|
| POZ / AOS | Pure Dense 1024D | 395 | 88,6% [85,3–91,7] | 96,0% | 97,5% [96,0–99,0] | 99,5% | 0,927 |
| POZ / AOS | Hybrid 1024D | 395 | 88,6% [85,6–91,7] | 97,0% | 97,7% [96,2–99,0] | 99,5% | 0,930 |
| POZ / AOS | Matryoshka 256D | 395 | 88,6% | no disponible | 97,0% | no disponible | no disponible |
| Categorías no vistas | Pure Dense 1024D | 602 | 70,8% [67,1–74,4] | 86,5% | 91,5% [89,2–93,7] | 97,5% | 0,795 |
| Categorías no vistas | Hybrid 1024D | 602 | 72,3% | no disponible | 91,9% | no disponible | no disponible |

Latencia por consulta en CPU (ONNX W8A32, 1024D): 43 ms con 4 hilos y 35 ms con 8 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: alrededor de 1,9 GB en fp32 (474 M de parámetros) y aproximadamente 1 GB en bf16; el repositorio ocupa 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32 o 1 GB para bf16; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A10, L4 o A100 mejoran el throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más; también funciona en CPU sin GPU.
- Opciones de despliegue: sentence-transformers (PyTorch), onnxruntime (backend CPU W8A32 con router.py), text-embeddings-inference (etiqueta text-embeddings-inference en el repo), endpoints compatibles de Hugging Face.
- Latencia y throughput: 43 ms por consulta en CPU a 4 hilos y 35 ms a 8 hilos (ONNX W8A32, 1024D); el throughput en GPU no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-med-icd10-router | 474 M | no disponible | Bi-encoder ICD-10-PL | Apache 2.0 | Hugging Face |
| OPI-PIB/pl-ModernBERT-large (base) | 474 M | no disponible | Encoder general polaco | no disponible en la informacion | Hugging Face |
| Sentence-transformers multilingües genéricos (por ejemplo, paraphrase-multilingual) | variable | variable | Embeddings generales | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otros routers ICD-10 en la información proporcionada. El modelo base pl-ModernBERT-large no está especializado en ICD-10 y requeriría un índice y ajuste propios para esta tarea.

## Limitaciones y advertencias

- Codifica una sola frase diagnóstica, no notas clínicas completas; no detecta negaciones, sospechas ni antecedentes ("bez objawów", "w wywiadzie").
- La similitud coseno no es una probabilidad calibrada; los umbrales de confianza deben calibrarse con datos propios.
- El repositorio público no incluye el índice con descripciones de códigos ICD-10-PL; es necesario construirlo con una copia del diccionario obtenida legalmente.
- No es un producto sanitario y no debe usarse para facturación automática de prestaciones sin intervención humana.
- Rendimiento inferior en categorías de 3 caracteres no vistas en entrenamiento (Acc@1 del 72,3% en modo híbrido) frente al conjunto principal (88,6%).
- Solo soporta polaco; no hay soporte multilingüe declarado.
- Los sesgos del corpus clínico polaco subyacente no se documentan en la información disponible.
- Riesgo de alucinación de códigos: el ranking puede situar códigos plausibles pero incorrectos en posiciones altas; la validación por codificador médico es obligatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-med-icd10-router
- Modelo base: https://huggingface.co/OPI-PIB/pl-ModernBERT-large
- Documentación de sentence-transformers: https://www.sbert.net/
- Repositorio de onnxruntime: https://github.com/microsoft/onnxruntime
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
