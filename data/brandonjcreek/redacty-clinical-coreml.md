# brandonjcreek/redacty-clinical-coreml

## Resumen

Redacty clinical coreml es un paquete de tres modelos convertidos a Core ML para su uso dentro de Redacty, una aplicación de macOS que redacta información personal y de salud de documentos PDF. El repositorio no entrena modelos nuevos de reconocimiento de entidades: redistribuye dos conversiones de modelos OpenMed de tipo NER clínico (detección de enfermedades y de fármacos) junto con un clasificador propio de refinamiento derivado de microsoft/deberta-v3-small. Toda la inferencia se ejecuta en local en el Mac del usuario; los archivos solo se descargan.

La relevancia del paquete es práctica más que investigadora: ofrece artefactos Core ML listos para producción, con verificación SHA-256 de cada archivo y paridad de etiquetas comprobada frente a los modelos PyTorch originales. Los dos modelos clínicos se exportaron sin reentrenamiento con coremltools 9.0 a una entrada fija de 512 tokens, mientras que el modelo de refinamiento sí se ajustó con datos sintéticos y se convirtió a 128 tokens con pesos cuantizados en 8 bits.

Los modelos base son de tamaño pequeño (141M parámetros los clínicos, aproximadamente 141M el deberta-v3-small), lo que los hace adecuados para ejecución en dispositivo sin GPU dedicada. La licencia es Apache 2.0 y el repositorio ocupa 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-small como base del refinamiento; modelos NER clínicos de OpenMed de 141M) |
| Parametros totales | 141M en cada modelo clínico; aproximadamente 141M en el refinamiento (deberta-v3-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada fija en los modelos clínicos; 128 tokens en el modelo de refinamiento |
| Tipos de cuantizacion | Pesos 8-bit palettized en el modelo de refinamiento; los clínicos se distribuyen como modelo Core ML compilado (sin detalle de cuantización en la información) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (el modelo base deberta-v3-small es MIT, con aviso retenido) |
| Formato de pesos | Core ML compilado (model.mlmodelc) empaquetado en archivos .aar (Apple Archive) con tokenizer y etiquetas |

## Arquitectura y entrenamiento

Los dos modelos clínicos son conversiones directas de OpenMed-NER-DiseaseDetect-SuperClinical-141M y OpenMed-NER-PharmaDetect-SuperClinical-141M, sin reentrenamiento ni ajuste fino. La conversión se realizó con coremltools 9.0 (transformers 4.56.2, torch 2.7.0) a una entrada fija de 512 tokens, se verificó la paridad de etiquetas token a token frente al modelo PyTorch y se compiló a .mlmodelc. El proceso es reproducible: repetir la exportación produce archivos byte a byte idénticos. Las etiquetas son B/I-DISEASE para el modelo de enfermedades y B/I-CHEM para el de fármacos.

El modelo de refinamiento es un clasificador binario ajustado desde microsoft/deberta-v3-small con una cabeza de dos clases (lr 3e-5, 3 épocas, batch 32, 128 tokens, bf16, semilla 13), con hiperparámetros seleccionados solo sobre validación. Recibe un hallazgo incierto (posible nombre, ubicación o dato de contacto) en unos 200 caracteres de contexto junto con el modo de escaneo (PII o PHI) y devuelve la probabilidad de que el hallazgo sea realmente sensible. El entrenamiento usó exclusivamente datos sintéticos: documentos clínicos y de negocio generados con nombres, direcciones, identificadores y contactos ficticios. La conversión a Core ML usó 128 tokens y pesos 8-bit palettized, con paridad comprobada (IDs de token y probabilidades idénticas) sobre 6.674 entradas reservadas.

## Capacidades

- Reconocimiento de entidades nombradas clínicas: detección de diagnósticos y condiciones (etiquetas B/I-DISEASE) y de medicamentos (etiquetas B/I-CHEM).
- Clasificación de sensibilidad: el modelo de refinamiento puntúa la probabilidad de que un hallazgo sea información sensible en modo PII o PHI.
- Ejecución 100% en dispositivo: toda la inferencia ocurre en el Mac, sin envío de documentos a servidores externos.
- Verificación de integridad: cada archivo .aar y cada archivo descomprimido se comprueba contra digests SHA-256 incluidos en la aplicación.
- Integración con revisión humana: Redacty solo desactiva un hallazgo cuando todas sus apariciones puntuadas quedan por debajo de 0,01, y el revisor puede ver y reactivar lo desactivado.
- No soporta tool calling, agentes, visión, audio ni generación de texto; son modelos de clasificación y etiquetado de tokens.

## Casos de uso

- Redacción de historiales clínicos en macOS: los modelos marcan diagnósticos y medicamentos en documentos PDF para que un revisor humano los oculte antes de compartir el documento.
- Minimización de datos en investigación clínica: permite eliminar detalles de salud de conjuntos de documentos antes de su distribución, con revisión manual del resultado.
- Preparación de documentos para cumplimiento interno: el flujo de dos pasadas (detección más refinamiento) reduce falsos positivos en nombres, direcciones y contactos, lo que agiliza la revisión.
- Procesamiento local en entornos con restricciones de privacidad: al ejecutarse íntegramente en el dispositivo, encaja en organizaciones que no pueden enviar documentos a la nube.
- Filtrado previo en pipelines de anonimización: los modelos actúan como primera pasada que un sistema posterior o un humano completa, dado que no cubren procedimientos ni garantizan anonimización.
- Aplicaciones de escritorio con requisitos de integridad: el esquema de verificación SHA-256 y la reproducibilidad de la exportación facilitan auditorías de la cadena de suministro del modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ROC-AUC en datos reservados (modelo de refinamiento) | 0,90 a 0,96 según modo de escaneo y pipeline |
| Paridad de conversión (modelos clínicos) | Paridad de etiquetas token a token frente a PyTorch (sin cifra numérica publicada) |
| Paridad de conversión (refinamiento) | IDs de token y probabilidades idénticas sobre 6.674 entradas reservadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Ejecución en Apple Silicon mediante Core ML; no requiere GPU dedicada ni CUDA.
- VRAM estimada: no disponible; al ser modelos de 141M con pesos en 8 bits en el refinamiento, la huella es reducida y propia de inferencia en dispositivo.
- GPU recomendadas: no aplica en el sentido habitual; el destino es hardware Apple con Neural Engine o CPU/GPU integrada.
- Cabe en equipos de consumo: sí, en Macs con Apple Silicon; no se especifican modelos concretos ni requisitos mínimos de memoria.
- Opciones de despliegue: Core ML dentro de la aplicación Redacty; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Redacty clinical coreml (este) | 141M por modelo | 512 tokens (clínicos), 128 tokens (refinamiento) | NER clínico y clasificación de sensibilidad | Apache 2.0 | Core ML (.aar) |
| OpenMed-NER-DiseaseDetect-SuperClinical-141M | 141M | No disponible | NER de enfermedades | Apache 2.0 (según repositorio original) | PyTorch/safetensors |
| OpenMed-NER-PharmaDetect-SuperClinical-141M | 141M | No disponible | NER de fármacos | Apache 2.0 (según repositorio original) | PyTorch/safetensors |
| microsoft/deberta-v3-small | Aproximadamente 141M | 512 tokens | Clasificación general | MIT | PyTorch/safetensors |

La comparación de rendimiento frente a alternativas no está disponible: no se publican métricas comparativas con otros sistemas de redacción o NER clínico.

## Limitaciones y advertencias

- No es una garantía de anonimización: los modelos omiten entidades y no cubren procedimientos; todo resultado requiere revisión humana.
- No deben usarse como única base para cumplimiento normativo.
- El modelo de refinamiento puede juzgar erróneamente un hallazgo real como no sensible, por lo que Redacty mantiene esos hallazgos visibles para revisión.
- Los modelos clínicos solo detectan enfermedades y fármacos; no cubren otras categorías de información de salud.
- El refinamiento se entrenó exclusivamente con datos sintéticos, lo que puede no reflejar la distribución de documentos reales.
- No se documentan idiomas soportados ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero la atribución a OpenMed y el aviso MIT de Microsoft deben conservarse.
- El formato Core ML limita el despliegue a plataformas Apple; no hay artefactos para otros entornos.
- La entrada está fija a 512 tokens en los modelos clínicos, lo que trunca documentos más largos por segmentos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brandonjcreek/redacty-clinical-coreml
- Modelo base de enfermedades: https://huggingface.co/OpenMed/OpenMed-NER-DiseaseDetect-SuperClinical-141M
- Modelo base de fármacos: https://huggingface.co/OpenMed/OpenMed-NER-PharmaDetect-SuperClinical-141M
- Modelo base de refinamiento: https://huggingface.co/microsoft/deberta-v3-small
- Organización OpenMed: https://huggingface.co/OpenMed
