# joelhagvall/maskera-sv-ner

## Resumen

maskera-sv-ner es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto libre en sueco. Lo desarrolla joelhagvall como componente del proyecto maskera, una herramienta de anonimización que combina reglas deterministas para identificadores estructurados (personnummer, IBAN, teléfono, correo electrónico) con una capa de reconocimiento de entidades nombradas para capturar nombres, lugares, organizaciones y direcciones postales.

El modelo parte de KBLab/bert-base-swedish-cased (KB-BERT) y se ha destilado en un estudiante de 12 capas con embeddings factorizados de rango 384 y un vocabulario WordPiece sueco de 32k tokens. El resultado se distribuye como ONNX y se ejecuta directamente en el dispositivo mediante Transformers.js, tanto en navegador (WebGPU/WASM) como en Node.js, sin necesidad de servidor. El artefacto cuantizado por defecto ocupa unos 68 MB, lo que lo hace viable para despliegues en cliente.

Su relevancia actual reside en la combinación de tres factores: licencia MIT, ejecución local sin envío de datos a terceros y un rendimiento medido sobre conjuntos independientes en sueco (97,4 % en nombres, 98,3 % en lugares). Esto lo posiciona como pieza útil para flujos de cumplimiento del RGPD en los que el texto no puede salir del entorno del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT de 12 capas con embeddings factorizados de rango 384 y vocabulario WordPiece sueco de 32k |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (~68 MB), q8 int8 (~100 MB), fp32 (~392 MB) |
| Idiomas soportados | sueco (sv) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_q4.onnx, model_quantized.onnx, model.onnx) |

## Arquitectura y entrenamiento

El modelo es un BERT de 12 capas inicializado desde KBLab/bert-base-swedish-cased (KB-BERT, CC0), al que se le han aplicado embeddings factorizados de rango 384 para reducir el tamaño del artefacto. La cabeza de clasificación sigue el esquema BIO con cuatro tipos de entidad: PER (nombre de persona), LOC (lugar), ORG (organización) y ADR (dirección postal). El vocabulario es WordPiece sueco de 32k tokens, y el modelo es robusto tanto a minúsculas como a mayúsculas sostenidas.

El entrenamiento combina destilación desde varios profesores: KB-BERT (CC0), AI-Sweden-Models/roberta-large-1160k (MIT), AI-Sweden-Models/ModernBERT-large (Apache-2.0) y jonasaise/scandmmBERT-base-scandinavian (Apache-2.0). Sobre 18 estudiantes destilados se aplica un Model Soup alineado por vocabulario, mezclando recetas de texto natural libre con recetas estructuradas de predominio ModernBERT. La versión publicada es la v28, descrita como privacy-clean y fechada el 2026-12-09. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de tokens BIO para cuatro tipos de entidad: PER, LOC, ORG y ADR.
- Detección de PII en texto libre sueco, incluyendo nombres en minúscula y en mayúsculas sostenidas.
- Integración con la librería maskera, que combina reglas deterministas para identificadores estructurados con esta capa NER; en caso de solapamiento, las reglas tienen prioridad.
- Perfil clínico opcional (`profile: "clinical"`) que conserva medidas, dosis de medicamentos y términos asistenciales habituales mientras mantiene activas las reglas de identificadores.
- Ejecución en el dispositivo mediante Transformers.js en navegador (WebGPU/WASM) o Node.js.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión ni audio.

## Casos de uso

- Anonimización de textos en navegador para cumplimiento del RGPD: el modelo se ejecuta con Transformers.js en WebGPU o WASM, de modo que el texto del usuario nunca abandona el dispositivo; la cuantización q4 de 68 MB permite cargarlo en clientes sin infraestructura dedicada.
- Redacción de documentos clínicos: con `profile: "clinical"` se preservan medidas y dosis mientras se enmascaran nombres de pacientes, lugares y organizaciones, lo que encaja en flujos de investigación o publicación de historiales.
- Preprocesado de currículos y perfiles tipo LinkedIn: el modelo reporta un 99,1 % de span F1 y cero fugas sobre un conjunto sintético de estilo LinkedIn, útil para pipelines de selección de personal que deban eliminar datos personales antes del análisis.
- Limpieza de corpus para entrenamiento de modelos: detección de nombres, lugares y direcciones en conjuntos de texto sueco antes de su publicación o uso en entrenamiento, con un 4,5 % de falsos positivos en frases sin entidades sobre SUC y SIC2.
- Enmascarado de registros de atención al cliente: integración en Node.js para procesar conversaciones multi-turno y sustituir PII por marcadores tipados (`[NAMN_1]`, `[PLATS_1]`, `[ORGANISATION_1]`, `[ADRESS_1]`) antes del almacenamiento o del envío a terceros.
- Cumplimiento en aplicaciones de formularios y CRM: ejecución local en el navegador para validar y enmascarar campos de texto libre antes de que se sincronicen con un backend, reduciendo la superficie de exposición de datos personales.
- Análisis de blogs y redes sociales suecas: el modelo se ha evaluado sobre SIC2 (blogs suecos) y MultiCoNER v2 sueco, por lo que es adecuado para tareas de moderación o investigación que requieran localizar menciones a personas y organizaciones en texto informal.

## Benchmarks y rendimiento

Evaluación independiente en sueco (23.980 textos, ninguna fila en el entrenamiento de maskera), medida el 2026-12-09 sobre el artefacto q4:

| Categoría | Resultado |
|---|---:|
| Nombres | 97,4 % (12.245/12.570) |
| Nombres en minúscula | 94,9 % (4.584/4.829) |
| Lugares | 98,3 % (5.652/5.749) |
| Direcciones y códigos postales | 95,2 % (5.217/5.482) |
| Frases sin entidad con falso positivo (SUC + SIC2) | 4,5 % (488/10.800) |

Puertas de release sobre conjuntos sintéticos en sueco:

| Conjunto | Span F1 | Fugas | Notas |
|---|---:|---:|---|
| Curado (149 docs / 205 entidades) | 99,8 % | 0/205 | Incluye minúsculas y mayúsculas sostenidas |
| ADR sintético revisado (41 docs / 57 entidades) | 100,0 % | 0/57 | 100,0 % de recall y precisión |
| Estilo LinkedIn (32 docs / 53 entidades) | 99,1 % | 0/53 | Span exacto |
| Apellidos raros descomponibles (294 entidades) | no disponible | 1/294 | 99,66 % de recall enmascarado, 98,30 % tipado como PER |

Comparativa v28 frente a KBLab/bert-base-swedish-lowermix-reallysimple-ner (fp32, 496 MB) sobre 121 textos sintéticos en sueco (211 entidades PER/LOC/ORG):

| Casing | Modelo | Enmascarado | F1 tipado |
|---|---|---:|---:|
| Original | maskera-sv-ner v28 q4 | 100,0 % (211/211) | 92,7 % |
| Original | KBLab lowermix fp32 | 97,2 % (205/211) | 89,4 % |
| Minúsculas | maskera-sv-ner v28 q4 | 100,0 % (211/211) | 92,9 % |
| Minúsculas | KBLab lowermix fp32 | 88,6 % (187/211) | 83,2 % |

El autor advierte que los conjuntos de las puertas de release y de la comparativa con KBLab son sintéticos y están acoplados al autor, por lo que deben interpretarse como evidencia direccional de regresión y no como un ranking universal independiente.

## Requisitos de hardware

- VRAM estimada: unos 68 MB para q4, unos 100 MB para q8 y unos 392 MB para fp32; el modelo es lo bastante pequeño para ejecutarse en CPU o GPU integrada.
- GPU recomendadas: no requiere GPU dedicada; en navegador puede aprovechar WebGPU. Para lotes grandes en servidor, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles, dado el tamaño del artefacto q4.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js, y la librería maskera (`createNerRecognizer`, `redactWithNer`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| maskera-sv-ner v28 q4 | no disponible (68 MB en q4) | no disponible | 92,7 % F1 tipado; 100 % enmascarado en prueba sintética | MIT | ONNX |
| KBLab/bert-base-swedish-lowermix-reallysimple-ner | no disponible (496 MB en fp32) | no disponible | 89,4 % F1 tipado; 97,2 % enmascarado en la misma prueba | no disponible | safetensors/PyTorch |
| KBLab/bert-base-swedish-cased (modelo base) | no disponible | no disponible | no disponible para NER de PII | CC0 | safetensors/PyTorch |

La comparativa se limita a modelos con soporte explícito de sueco; no se dispone de datos frente a otros detectores de PII multilingües en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta sueco; no se ha evaluado su comportamiento en otros idiomas.
- Los conjuntos de las puertas de release y de la comparativa con KBLab son sintéticos y acoplados al autor; el propio autor pide tratarlos como evidencia direccional.
- Un 4,5 % de frases sin entidad en SUC y SIC2 generan al menos un falso positivo, lo que puede provocar enmascarados innecesarios en texto limpio.
- Los apellidos raros descomponibles presentan una fuga de 1/294 en la evaluación, lo que indica que el enmascarado no es perfecto en casos límite.
- No se documentan sesgos demográficos ni geográficos específicos; al entrenarse sobre corpus suecos, puede reflejar la distribución de nombres y lugares de esos datos.
- Riesgo de alucinación no aplica en sentido generativo (es un modelo de clasificación), pero sí existe riesgo de clasificaciones erróneas en entidades ambiguas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo; la validación en producción corre a cargo del integrador.
- No se especifican la longitud de contexto ni el número de tokens de entrenamiento, lo que limita la planificación de despliegues con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joelhagvall/maskera-sv-ner
- Repositorio maskera: https://github.com/joelhagvall/maskera
- Documentación de benchmarks: https://github.com/joelhagvall/maskera/blob/main/docs/BENCHMARKS.md
- Demo: https://maskera.dev
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Modelo base: https://huggingface.co/KBLab/bert-base-swedish-cased
- Profesor roberta-large-1160k: https://huggingface.co/AI-Sweden-Models/roberta-large-1160k
- Profesor ModernBERT-large: https://huggingface.co/AI-Sweden-Models/ModernBERT-large
- Profesor scandmmBERT-base-scandinavian: https://huggingface.co/jonasaise/scandmmBERT-base-scandinavian
- Modelo comparable KBLab lowermix: https://huggingface.co/KBLab/bert-base-swedish-lowermix-reallysimple-ner
