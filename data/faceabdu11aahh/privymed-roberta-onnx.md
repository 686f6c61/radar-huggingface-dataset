# faceabdu11aahh/privymed-roberta-onnx

## Resumen

PrivyMed RoBERTa (ONNX fp32) es un clasificador de tokens basado en `roberta-base` afinado para la deteccion de informacion personal identificable (PII) en notas clinicas de estilo sintetico. Lo desarrolla el usuario faceabdu11aahh y se distribuye como artefacto de investigacion y docencia, no como herramienta certificada de desidentificacion. El modelo etiqueta nueve tipos de entidad: PATIENT, STAFF, DATE, PHONE, EMAIL, CNIC, ID, ADDRESS y HOSPITAL, con especial atencion al contexto pakistani (el CNIC es el documento nacional de identidad de Pakistan) combinado con formatos internacionales.

La relevancia practica del modelo esta en su empaquetado: se exporta a ONNX en precision fp32 y se ejecuta con ONNX Runtime, sin necesidad de PyTorch en produccion. Esto reduce la huella de dependencias y facilita el despliegue en entornos con requisitos estrictos de runtime. El repositorio ocupa 0,6 GB e incluye el grafo ONNX, el tokenizador, el mapa de etiquetas y registros de exportacion con hashes SHA-256 y verificacion de paridad de logits frente al checkpoint original de PyTorch.

El punto critico es que el corpus de entrenamiento es **completamente sintetico**, generado con plantillas, pools finitos de nombres y ruido anadido. No hay medicion de rendimiento sobre texto clinico real, y el propio autor advierte que se espera inferior. La unica metrica publicada es F1 estricto de 0,984 sobre el split de desarrollo (600 documentos sinteticos), con 13 caracteres de PII filtrados de 105.050. Los conjuntos de test retenidos (test-ID y test-OOD) quedan pendientes de evaluacion en el hito 8 del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) con cabeza de clasificacion de tokens |
| Parametros totales | no disponible (derivado de `roberta-base`, aproximadamente 125 M; el autor no lo explicita) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de RoBERTa base, 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | fp32 (unica variante publicada: `model.fp32.onnx`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.fp32.onnx`), tokenizador en `tokenizer.json` y `tokenizer_config.json` |
| Tarea | Token classification (NER de PII) |
| Etiquetas | PATIENT, STAFF, DATE, PHONE, EMAIL, CNIC, ID, ADDRESS, HOSPITAL |
| Runtime | ONNX Runtime (sin dependencia de PyTorch) |
| Tamano del repositorio | 0,6 GB |
| Descargas | 27 |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo parte de `roberta-base`, un transformer encoder con atencion bidireccional completa, y anade una cabeza de clasificacion por token sobre las representaciones contextuales. La eleccion de RoBERTa frente a alternativas tipo BERT se justifica por su entrenamiento mas prolongado y con masking dinamico, lo que suele traducirse en mejores representaciones contextuales para tareas de etiquetado secuencial. El checkpoint se exporta a ONNX en fp32 y el autor documenta paridad de logits con PyTorch: el modelo ONNX reproduce el checkpoint original span por span en los 600 documentos de desarrollo (experimento E-009).

El entrenamiento se realizo sobre un corpus **totalmente sintetico** de notas clinicas de estilo pakistani e internacional, generado mediante plantillas con pools finitos de nombres y ruido inyectado. No se documenta en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (poco probables en una tarea de etiquetado). El codigo de generacion de datos, entrenamiento y evaluacion esta publico en el repositorio de GitHub del autor, con los experimentos E-003 a E-010 descritos en `docs/EXPERIMENTS.md`. El repositorio incluye ademas `privymed_train_record.json` con la configuracion de entrenamiento y los hashes de los datos, y `privymed_onnx_record.json` con el SHA-256 de cada fichero exportado.

## Capacidades

- Deteccion y etiquetado de nueve tipos de entidad PII en texto clinico de estilo sintetico: nombres de pacientes y personal, fechas, telefonos, correos electronicos, CNIC (documento nacional pakistani), identificadores genericos, direcciones y hospitales.
- Clasificacion de tokens a nivel de span, adecuada para tareas de redaccion o enmascarado de entidades.
- Inferencia via ONNX Runtime sin PyTorch, lo que simplifica el despliegue en entornos con dependencias minimas.
- Ejecucion en CPU sin GPU dedicada, dado el tamano del modelo y la exportacion fp32.
- Capacidad multilingue: limitada al ingles segun la model card; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento. Es un modelo puramente discriminativo de etiquetado.

## Casos de uso

- **Investigacion comparativa de tecnicas de desidentificacion**: el modelo sirve como linea base reproducible para comparar enfoques (reglas, otros NER, modelos generativos) sobre el mismo corpus sintetico, gracias a los registros de entrenamiento y evaluacion publicados.
- **Docencia en privacidad de datos clinicos**: permite montar practicas donde el alumnado entrena o evalua clasificadores de PII sin exponer datos reales de pacientes, usando el generador sintetico del repositorio.
- **Demostracion del pipeline PrivyMed**: el modelo esta pensado para alimentar la demo del proyecto, mostrando de extremo a extremo la deteccion y el enmascarado de entidades en notas clinicas falsas.
- **Prototipado de redaccion de PII en entornos sin PyTorch**: al ejecutarse con ONNX Runtime, encaja en servicios ligeros o contenedores minimos donde anadir PyTorch no es viable.
- **Pruebas de integracion de clasificadores de tokens en CI**: el formato ONNX y los hashes de verificacion permiten validar que el modelo desplegado coincide bit a bit con el artefacto publicado.
- **Generacion de datos etiquetados para aumentar otros modelos**: las predicciones sobre el corpus sintetico pueden usarse como pseudoetiquetas para preentrenar o calibrar otros sistemas de NER clinico antes de pasar a datos reales.
- **Evaluacion de robustez ante formatos no vistos**: el diseno del proyecto contempla un split test-OOD especifico para medir el comportamiento ante formatos fuera de distribucion, util para estudiar la generalizacion de NER de PII.

## Benchmarks y rendimiento

Unicamente existen resultados sobre el split de desarrollo en el momento de redactar esta ficha. Los conjuntos de test retenidos (test-ID y test-OOD) se evaluaran una sola vez en el hito 8 del proyecto.

| Split | F1 estricto | Caracteres de PII filtrados | Fuente |
|---|---:|---:|---|
| dev (600 documentos sinteticos) | 0,984 | 13 de 105.050 | E-009 (`reports/eval/onnx_v1_dev_variantfp32.json`) |

El modelo ONNX fp32 reproduce el checkpoint de PyTorch span por span en los 600 documentos de desarrollo (E-009). No se han publicado resultados sobre MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ya que no aplican a una tarea de token classification.

## Requisitos de hardware

- **VRAM estimada**: al ser un modelo de aproximadamente 125 M de parametros en fp32, el grafo ONNX ocupa del orden de 0,5 GB en disco; la memoria en tiempo de ejecucion es moderada y cabe holgadamente en CPU.
- **GPU recomendadas**: no requiere GPU. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) puede ejecutarlo con latencia muy baja, pero el diseno apunta a inferencia en CPU.
- **Consumer GPU**: si, cabe en cualquier GPU consumer e incluso en CPU sin aceleracion dedicada.
- **Opciones de despliegue**: ONNX Runtime (runtime nativo del modelo), con posibilidad de servir mediante contenedores ligeros. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificacion.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrivyMed RoBERTa ONNX | ~125 M (derivado de roberta-base) | no disponible (512 por herencia) | NER de PII clinica sintetica, 9 etiquetas | MIT | Hugging Face, ONNX |
| roberta-base (Facebook AI) | 125 M | 512 | Representaciones generales; requiere fine-tuning | MIT | Hugging Face |
| Modelos NER clinicos tipo BioBERT/ClinicalBERT | ~110 M | 512 | NER biomedico general | varian (MIT/Apache) | Hugging Face |
| Spacy o Presidio para PII | no aplica (basados en reglas o modelos pequenos) | variable | Deteccion de PII en texto general | MIT/Apache | Librerias |

La comparacion directa con alternativas de desidentificacion clinica es limitada porque PrivyMed se entrena exclusivamente con datos sinteticos y no publica evaluacion sobre texto real. Frente a roberta-base, la diferencia esta en el fine-tuning especifico y en la exportacion ONNX; frente a soluciones basadas en reglas como Presidio, el enfoque neuronal ofrece mejor tolerancia a variaciones de formato, aunque sin validacion fuera del dominio sintetico.

## Limitaciones y advertencias

- **Datos de entrenamiento exclusivamente sinteticos**: el generador usa plantillas y pools finitos de nombres mas ruido. El rendimiento sobre texto clinico real no se ha medido y se espera inferior al 0,984 de desarrollo.
- **No es una herramienta certificada de desidentificacion**: el autor lo declara explicitamente como artefacto de investigacion y docencia, sin reclamacion de cumplimiento normativo (HIPAA, GDPR u otros).
- **Uso prohibido con datos reales de pacientes**: la model card indica "not for real patient data". Emplearlo con informacion clinica real es responsabilidad del usuario y no esta respaldado por el autor.
- **Cobertura incompleta**: etiquetar los nueve tipos de entidad no equivale a anonimizar. Los cuasi-identificadores (diagnosticos raros, edades, localidades pequenas) no estan cubiertos y pueden permitir reidentificacion.
- **Robustez ante formatos no vistos sin medir**: el split test-OOD que evaluaria esta cuestion esta pendiente (hito 8). No hay evidencia publicada de generalizacion fuera de distribucion.
- **Solo ingles**: no se declaran capacidades en otros idiomas, lo que limita su uso en entornos hispanohablantes sin un fine-tuning adicional.
- **Riesgo de alucinacion**: inherente a los clasificadores de tokens; puede etiquetar como PII fragmentos que no lo son o dejar pasar entidades con formatos atipicos.
- **Sesgos del generador sintetico**: los pools de nombres y formatos reflejan el diseno del generador (contexto pakistani e internacional), lo que puede introducir sesgos de cobertura hacia esos formatos.
- **Licencia MIT**: permisiva para uso comercial, pero la ausencia de validacion sobre datos reales desaconseja su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faceabdu11aahh/privymed-roberta-onnx
- Repositorio del proyecto (codigo, generador de datos, experimentos): https://github.com/abdu11ah11-code/privymedAI
- Documentacion de experimentos: `docs/EXPERIMENTS.md` (experimentos E-003 a E-010) dentro del repositorio anterior
- Informe de evaluacion en desarrollo: `reports/eval/onnx_v1_dev_variantfp32.json` dentro del repositorio anterior
