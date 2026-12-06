# gatheluck/raev2-k7-lvis-v1-probes

## Resumen

RAEv2 K7 LVIS v1 probes es un conjunto de readouts (sondas lineales y atencionales) entrenados por el equipo Vision Model Baselines de gatheluck para la Figura 5 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo autonomo: son pesos de cabezas de evaluacion que se acoplan a un DINOv3 ViT-L/16 congelado (facebook/dinov3-vitl16-pretrain-lvd1689m) para medir la calidad de las representaciones del tokenizer RAEv2 K7 en la tarea de segmentacion de instancias de LVIS v1.

El paquete contiene dos ficheros safetensors, uno por protocolo de lectura: una sonda lineal (LP) con mask AP de 16,63 y una sonda atencional (AP) con mask AP de 16,13, ambas entrenadas durante 12 epocas con semilla 0 sobre el split de validacion de LVIS v1 (19.809 imagenes, hasta 300 detecciones por imagen). El tokenizer K7 lee caracteristicas de parche de las capas 11, 13, 15, 17, 19, 21 y 23 (indexadas desde cero), las promedia y anade la media espacial broadcast de la ultima capa seleccionada, excluyendo CLS y tokens de registro.

Su relevancia es metodologica: sirve como referencia reproducible para comparar baselines de vision bajo un protocolo fijo, con digest del modelo base, nombres y formas de tensores documentados en task_config.json. El generador de difusion y el decodificador del pipeline RAEv2 no se utilizan en estos readouts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas (lineal y atencional) sobre DINOv3 ViT-L/16 congelado; tokenizer RAEv2 K7 |
| Parametros totales | no disponible (el repo pesa 0,2 GB; el backbone DINOv3 ViT-L/16 se distribuye aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no procesa texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | safetensors (lp-seed-0.safetensors, ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El backbone es DINOv3 ViT-L/16 en variante pretrain-lvd1689m, un transformer de vision con parches de 16x16 que permanece congelado durante todo el proceso. Sobre sus caracteristicas se entrenan dos readouts independientes con semilla 0: una sonda lineal (LP) y una sonda atencional (AP). El tokenizer K7 define la interfaz de caracteristicas: toma las salidas de las capas 11, 13, 15, 17, 19, 21 y 23 (zero-based), las promedia y suma la media espacial broadcast de la ultima capa seleccionada, descartando CLS y tokens de registro.

El entrenamiento se realiza sobre el split de validacion de LVIS v1 (19.809 imagenes) durante 12 epocas, evaluando con mask AP y un maximo de 300 detecciones por imagen. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de LVIS v1, ni el uso de RLHF/DPO (no aplica a un modelo de vision de este tipo). El export de los readouts se verifico byte a byte contra el modelo de entrenamiento original en tres ejemplos reales de evaluacion, un chequeo de exportacion distinto de las puntuaciones completas reportadas en las Tablas 27 y 28 del material suplementario.

## Capacidades

- Extraccion de caracteristicas visuales mediante el tokenizer K7 sobre DINOv3 ViT-L/16 congelado.
- Segmentacion de instancias (mask AP) en el benchmark LVIS v1 mediante sonda lineal o atencional.
- Evaluacion reproducible de baselines de vision con protocolo fijo (task_config.json registra protocolo, interfaz de caracteristicas, digest del modelo base, nombres, formas y dtypes de tensores).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: es un modelo puramente visual.
- No incluye modo thinking, vision generativa, audio ni decodificador: el generador de difusion y el decodificador de RAEv2 quedan fuera de estos pesos.

## Casos de uso

- Reproduccion de la Figura 5 del articulo: cargar el DINOv3 ViT-L/16 congelado, asignar los tensores de la sonda y recalcular mask AP sobre LVIS v1 para verificar los valores 16,63 (LP) y 16,13 (AP).
- Comparacion de tokenizers de vision: usar K7 como referencia fija y sustituir la interfaz de caracteristicas para medir el impacto en segmentacion de instancias bajo el mismo protocolo.
- Auditoria de baselines en investigacion: el task_config.json con digest del modelo base y formas de tensores permite validar que la evaluacion se ejecuta exactamente como se entreno.
- Seleccion de backbone para pipelines de vision: comparar las representaciones de DINOv3 ViT-L/16 frente a alternativas antes de invertir en fine-tuning completo.
- Docencia y formacion: ejemplo minimalista de evaluacion lineal y atencional sobre caracteristicas congeladas, con pesos y protocolo publicos.
- Verificacion de integridad de export: comprobar que los tensores exportados coinciden con el modelo de entrenamiento en ejemplos reales, tal como hizo el equipo en tres casos.

## Benchmarks y rendimiento

| Readout | mask AP | Epoca | Pesos |
|---|---:|---:|---|
| LP (lineal) | 16,63 | 12 | weights/lp-seed-0.safetensors |
| AP (atencional) | 16,13 | 12 | weights/ap-seed-0.safetensors |

Evaluacion sobre LVIS v1 validation, 19.809 imagenes, mask AP con hasta 300 detecciones por imagen. No se han publicado en la informacion disponible resultados comparativos con otros modelos ni puntuaciones de MMLU, HumanEval o GSM8K (no aplican a un modelo de vision).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de sondas pesa 0,2 GB, pero requiere cargar aparte el DINOv3 ViT-L/16 congelado, cuyo peso adicional no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del backbone ViT-L/16, se necesita una GPU con memoria suficiente para el modelo base completo; no se especifica cual.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de vision de este tipo); el flujo indicado es construir el modelo de evaluacion, cargar el base de Meta y asignar los tensores de la sonda.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAEv2 K7 LVIS v1 probes (este) | no disponible (sondas sobre ViT-L/16) | no aplica | Segmentacion de instancias LVIS v1 | DINOv3 License | Hugging Face (0 descargas) |
| DINOv3 ViT-L/16 (base) | no disponible en la informacion | no aplica | Vision general (backbone) | DINOv3 License | Hugging Face (facebook) |
| Otras sondas de Vision Model Baselines | no disponible | no aplica | Baselines de vision | no disponible | Repositorio del proyecto |

No se dispone en la informacion proporcionada de modelos comparables adicionales con parametros, contexto y rendimiento documentados.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el DINOv3 ViT-L/16 congelado y el pipeline de evaluacion correcto, los pesos no producen predicciones utiles.
- Solo evalua segmentacion de instancias en LVIS v1; no cubre otras tareas de vision ni generacion.
- Los valores de mask AP (16,63 y 16,13) son bajos en terminos absolutos y corresponden a un protocolo de evaluacion concreto; no deben interpretarse como rendimiento de produccion.
- El chequeo de exportacion se limita a tres ejemplos reales y no equivale a la validacion completa de las Tablas 27 y 28.
- Licencia DINOv3 License: restricciones para uso comercial no detalladas en la informacion disponible; revisar LICENSE y NOTICE antes de cualquier uso en produccion.
- Sin soporte de texto, multilingue ni tool calling; no apto para tareas de lenguaje.
- Riesgo de sesgos y alucinacion no documentado en la informacion disponible (no aplica al no ser generativo, pero el backbone hereda los sesgos de su dataset de preentrenamiento).
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-lvis-v1-probes
- Modelo base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Recursos del proyecto y articulo: https://gatheluck.github.io/VisionModelBaselines/
- Repositorio de codigo y protocolos de evaluacion: https://github.com/gatheluck/VisionModelBaselines
- Configuracion de tarea: task_config.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Atribuciones: NOTICE (en el repositorio del modelo)
