# brennocm/PII-BR

## Resumen

PII-BR es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de datos personales en portugues de Brasil. Lo desarrolla brennocm como un fine-tuning del BERTimbau base (neuralmind/bert-base-portuguese-cased) sobre un dataset sintetico propio, con el objetivo de facilitar la anonimizacion de logs, tickets de soporte, correos electronicos y documentos bajo el marco de la Lei Geral de Protecao de Dados (LGPD) brasileña.

El modelo identifica nueve tipos de entidad mediante etiquetado BIO: NOME, CPF, CNPJ, RG, TELEFONE, EMAIL, ENDERECO, CEP y DATA_NASC. Su planteamiento no es sustituir las reglas deterministicas, sino complementarlas: el autor recomienda un pipeline hibrido donde el modelo cubre las entidades que dependen del contexto (nombres, direcciones, RG, fecha de nacimiento) y las expresiones regulares con validacion de digito verificador cubren los identificadores con formato fijo (CPF, CNPJ, telefono, email, CEP).

Con 108,3 millones de parametros y un repositorio de 0,6 GB, es un modelo compacto que puede ejecutarse en CPU con latencia mediana de 0,25 segundos sobre textos de 720 caracteres, lo que lo hace viable para su integracion en pipelines de saneamiento de datos en produccion sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), fine-tuning para token classification con etiquetado BIO |
| Parametros totales | 108.347.155 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana estandar de BERT; el autor recomienda stride=64 para textos largos en ventanas solapadas) |
| Tipos de cuantizacion | int8 dinamico (usado en el Space y en NerModel); fp32 disponible |
| Idiomas soportados | portugues de Brasil (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de BERTimbau base, un encoder transformer de 12 capas y 768 dimensiones de representacion entrenado sobre corpus en portugues de Brasil. Sobre esa base se aplica un fine-tuning para token classification con esquema BIO sobre el dataset sintetico PII-BR, tambien publicado por el autor. El dataset se organiza en tres splits de evaluacion con dificultad creciente: `test` (mismos templates de entrenamiento con valores nuevos), `test_hard` (templates nunca vistos) y `test_real` (frases escritas manualmente, fuera del sistema de templates).

La innovacion principal no reside en la arquitectura sino en el diseno del pipeline: el modelo se concibe como el componente contextual de un sistema hibrido en el que las reglas deterministicas con digito verificador se encargan de los identificadores con formato rigido. El autor publica el paquete `pii_br` con clases Detector y Masker que orquestan ambos componentes. La cuantizacion int8 dinamica introduce una perdida minima: en `test_real`, el F1 por solapamiento pasa de 0,944 en fp32 a 0,941 en int8. No se documenta en la informacion disponible el volumen de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo NER).

## Capacidades

- Deteccion de nueve tipos de dato personal en texto: NOME, CPF, CNPJ, RG, TELEFONE, EMAIL, ENDERECO, CEP y DATA_NASC.
- Etiquetado BIO a nivel de token con agregacion de spans mediante `aggregation_strategy="first"`.
- Procesamiento de textos largos mediante ventanas solapadas con `stride=64`.
- Integracion con el paquete `pii_br` para deteccion y enmascaramiento (redaccion, sustitucion por etiqueta).
- Ejecucion en CPU con cuantizacion int8 dinamica, sin requerir GPU.
- Exportacion a ONNX ademas de safetensors.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento; es un modelo exclusivamente extractivo de NER.

## Casos de uso

- Saneamiento de logs de aplicacion: el pipeline hibrido detecta nombres, direcciones y fechas de nacimiento en lineas de log mientras las reglas capturan CPF, CEP y telefonos, permitiendo almacenar logs sin datos personales y cumplir con la LGPD.
- Anonimizacion de tickets de soporte: los tickets suelen contener nombres, direcciones y documentos en texto libre; el modelo los enmascara antes de enviarlos a sistemas de analitica o a modelos externos.
- Redaccion de correos electronicos antes de su archivado: el pipeline detecta entidades contextuales (NOME, ENDERECO, RG) que los reconocedores basados solo en patrones no cubren.
- Preprocesamiento para entrenamiento de modelos: eliminar datos personales de corpus de texto en portugues antes de usarlos en fine-tuning o en pipelines de RAG.
- Cumplimiento normativo en entornos sanitarios o financieros: deteccion de datos personales en documentos antes de su comparticion con terceros, con trazabilidad de spans detectados.
- Enmascaramiento en streaming de atencion al cliente: la latencia mediana de 0,25 s en CPU sobre 720 caracteres permite procesar mensajes en tiempo casi real en un servicio de chat.
- Auditoria de datasets: ejecucion por lotes sobre corpus para identificar que proporciones contienen datos personales y que tipo de entidad predomina.

## Benchmarks y rendimiento

Metricas por span en caracteres con umbral de confianza 0,5. F1 por solapamiento cuenta como acierto cuando el rotulo coincide y el trecho se solapa con la referencia; F1 exacto exige bordes identicos.

| Sistema | Split | Precision | Recall | F1 (solapamiento) | F1 (exacto) |
|---|---|---|---|---|---|
| Solo regex | test | 0,998 | 0,419 | 0,590 | 0,576 |
| Presidio (pt) | test | 0,654 | 0,602 | 0,627 | 0,491 |
| Solo modelo (fp32) | test | 1,000 | 0,998 | 0,999 | 0,999 |
| Solo modelo (int8) | test | 1,000 | 0,998 | 0,999 | 0,999 |
| Hibrido | test | 0,999 | 1,000 | 0,999 | 0,989 |
| Solo regex | test_hard | 0,997 | 0,479 | 0,647 | 0,612 |
| Presidio (pt) | test_hard | 0,728 | 0,568 | 0,638 | 0,484 |
| Solo modelo (fp32) | test_hard | 0,984 | 0,993 | 0,989 | 0,979 |
| Solo modelo (int8) | test_hard | 0,987 | 0,992 | 0,990 | 0,981 |
| Hibrido | test_hard | 0,989 | 0,998 | 0,994 | 0,961 |
| Solo regex | test_real | 0,989 | 0,450 | 0,619 | 0,599 |
| Presidio (pt) | test_real | 0,595 | 0,604 | 0,600 | 0,452 |
| Solo modelo (fp32) | test_real | 0,928 | 0,960 | 0,944 | 0,920 |
| Solo modelo (int8) | test_real | 0,928 | 0,955 | 0,941 | 0,917 |
| Hibrido | test_real | 0,939 | 0,990 | 0,964 | 0,925 |

F1 estricto por token (seqeval, IOB2) del modelo sin reglas:

| Split | Precision | Recall | F1 |
|---|---|---|---|
| test | 0,999 | 1,000 | 1,000 |
| test_hard | 0,975 | 0,987 | 0,981 |
| test_real | 0,890 | 0,921 | 0,905 |

Rendimiento por entidad del pipeline hibrido (F1 por solapamiento): en `test_real`, NOME alcanza 0,980, CPF 0,913, CNPJ 1,000, RG 0,800, TELEFONE 0,981, EMAIL 1,000, ENDERECO 0,914, CEP 0,957 y DATA_NASC 1,000. Las entidades mas debiles son RG (precision 0,667) y CPF (precision 0,840), donde las reglas de digito verificador compensan.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB en fp32 y en torno a 0,15 GB en int8 dinamico para los pesos; la inferencia en CPU es viable.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) acelera la inferencia, pero el caso de uso documentado es CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con pipeline de token-classification, ONNX Runtime, y el paquete `pii_br` con NerModel. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a modelos generativos).
- Latencia: mediana de 0,25 s sobre 720 caracteres en CPU con int8 dinamico. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PII-BR | 108 M | 512 tokens | NER + reglas hibridas, 9 entidades BR | MIT | Hugging Face, GitHub, Space |
| Presidio (con spaCy pt_core_news_lg) | no disponible (depende del modelo spaCy) | no disponible | Reconocedores por reglas y NER generico | MIT (Presidio) | Open source |
| BERTimbau base (sin fine-tuning) | 108 M | 512 tokens | Encoder generico en portugues, sin NER de PII | MIT | Hugging Face |

Frente a Presidio, el pipeline hibrido de PII-BR obtiene F1 por solapamiento de 0,964 en `test_real` frente a 0,600, principalmente porque Presidio carece de reconocedores para CPF, CNPJ, RG y CEP. Frente a regex puro, el hibrido mejora el recall de 0,450 a 0,990 en `test_real` manteniendo precision de 0,939.

## Limitaciones y advertencias

- El entrenamiento se basa en un dataset sintetico generado por templates; aunque se evalua en `test_real`, el dominio cubierto puede no representar toda la variabilidad de textos reales.
- Falsos negativos documentados: CEP sin formato en rutas de log (`93228670`), apellidos aislados en contextos con abreviaturas (`Santos` tras `Cb.`) y falsos positivos como numeros de pedido largos clasificados como TELEFONE.
- Precision baja en RG (0,667) y CPF (0,840) en `test_real`; el autor recomienda no usar el modelo aislado para estos identificadores, sino el pipeline hibrido con validacion de digito verificador.
- El modelo esta entrenado exclusivamente para portugues de Brasil; no cubre otros idiomas ni variantes del portugues europeo.
- Ventana de contexto de 512 tokens: los textos mas largos requieren segmentacion con solapamiento, lo que puede fragmentar entidades en los bordes.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el cumplimiento efectivo de la LGPD recae en el integrador; el modelo no garantiza deteccion completa.
- No se documentan evaluaciones de sesgo por subgrupos demograficos; la deteccion de NOME puede verse afectada por la distribucion de nombres del dataset sintetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brennocm/PII-BR
- Dataset: https://huggingface.co/datasets/brennocm/PII-BR
- Demo (Space): https://huggingface.co/spaces/brennocm/PII-BR
- Codigo y notebook de entrenamiento: https://github.com/brennocm/PII-BR
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
