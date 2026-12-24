# AnSriv548/adaption_product_recall_followup

## Resumen

Second Notice es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario AnSriv548 y entrenado con AutoScientist de Adaption (SFT sobre datos en formato chat). Su proposito es muy concreto: dado un conjunto de pasajes oficiales de retirada de producto (recall) y un historial de servicio ficticio, el adaptador propone cobertura, una accion administrativa, el estado de la remediacion, los IDs de los pasajes que sustentan la decision y la informacion que falta.

El artefacto es pequeno (0.4 GB en el repositorio) y no contiene pesos completos, sino los tensores del adaptador en FP32 sobre el Qwen3.5-4B de 4.000 millones de parametros. Es relevante como ejemplo de adaptacion de dominio muy estrecha con LoRA de rango 64 y como caso de estudio metodologico: la propia model card documenta de forma inusualmente honesta las limitaciones de sus evaluaciones exploratorias (muestras de 8 y 12 casos, etiquetas sin revision humana independiente, resultados de preferencia que favorecen al modelo base en un 72 % frente al 28 % del adaptador).

Por tanto, debe tratarse como un experimento de investigacion reproducible mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B; modulos entrenados: k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj (r=64, alpha=128, dropout=0.1) |
| Parametros totales | No disponible para el adaptador; modelo base de 4B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador en FP32 (sin cuantizar); en la comparativa local se uso el base en Q4_K_M convertido a GGUF. Otros formatos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | other (no se detallan terminos concretos en la informacion disponible) |
| Formato de pesos | safetensors (adaptador PEFT); conversion a GGUF realizada para la comparativa local, sin paridad numerica establecida con el export PEFT original |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT sobre el modelo base Qwen/Qwen3.5-4B mediante AutoScientist de Adaption, con datos en formato chat. Hiperparametros declarados: LoRA r=64, alpha=128, dropout=0.1, 2 epocas, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0.03, weight decay 0.01, max_grad_norm 1, train_on_inputs activado, batch_size "max" y 5 evaluaciones intermedias. El entrenamiento se hizo en BF16 con pesos maestros FP32, y el adaptador se exporta directamente desde esos pesos maestros en FP32 sin cuantizar.

Sobre los datos hay cifras discrepantes segun la fuente dentro de la propia model card: la seccion de entrenamiento habla de 942 filas con distribucion de dominio product-advice (68 %), legal (29 %), technology (2 %) y el resto en 0 %; la seccion de auditoria piloto indica que los 1.200 ejemplos de entrenamiento enviados derivan de cinco grupos de campana e historiales de servicio ficticios, y advierte que el recuento de filas no equivale a recuentos independientes de campanas. No hay evidencia de RLHF ni DPO; el metodo es SFT puro. La exportacion de plataforma identifica la arquitectura publica del base pero no fija una revision concreta del modelo base.

## Capacidades

- Generacion de decisiones administrativas estructuradas sobre casos de retirada de producto: cobertura, accion administrativa, estado de remediacion, IDs de pasajes de apoyo e informacion faltante.
- Recuperacion y cita de evidencia: el adaptador produce IDs de pasaje exactos que respaldan cada decision (11/12 aciertos en la comparativa local de 12 casos).
- Seguimiento multi-paso limitado: razonamiento sobre un historial de servicio y pasajes de normativa para decidir acciones de seguimiento.
- Deteccion de contactos requeridos faltantes y prevencion de cierres falsos (0 cierres falsos frente a 1 del base en la muestra de 12; 0 frente a 1 en la de 8).
- Salida restringida mediante decodificacion con restricciones (constrained decoding) en los experimentos reportados.
- Capacidad multilingue: solo ingles declarado.
- Sin capacidades de vision, audio ni tool calling documentadas.

## Casos de uso

- Revision de expedientes de retirada de producto en un flujo interno: el adaptador recibe los pasajes normativos oficiales y el historial del cliente y devuelve accion, cobertura y evidencia citada, reduciendo el tiempo de triaje manual de los analistas.
- Generacion de borradores de accion administrativa: en lugar de que un revisor escriba la decision desde cero, el adaptador propone una decision anclada a IDs de pasaje concretos que el revisor valida.
- Control de calidad sobre cierres de casos: el adaptador marca contactos requeridos no realizados y evita cierres prematuros, util como segunda capa de verificacion en un sistema de gestion de reclamaciones.
- Filtrado de informacion faltante: la salida de "missing information" permite lanzar automaticamente peticiones al cliente antes de escalar el caso.
- Investigacion reproducible sobre adaptacion de dominio: el bundle incluye construccion de casos respaldada por fuentes, predicciones exactas, scorer y auditoria de datos, lo que permite reutilizar la metodologia en otros dominios regulados.
- Evaluacion de tecnicas LoRA en modelos de 4B en CPU: la comparativa local con Q4_K_M ofrece un protocolo replicable para medir si un adaptador aporta algo frente al base con el mismo prompt y decodificacion restringida.
- Base para prototipos en legal-tech: dado que un 29 % de los datos de entrenamiento es de dominio legal, el adaptador puede servir de punto de partida para tareas de interpretacion de normativa con citas verificables, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta unicamente comparativas exploratorias locales:

| Medida | Base (Q4_K_M) | Adaptador |
|---|---:|---:|
| Accion correcta (12 casos) | 7/12 (58,3 %) | 12/12 (100 %) |
| Decision correcta con evidencia exacta (12 casos) | 2/12 (16,7 %) | 11/12 (91,7 %) |
| Contactos requeridos omitidos (12 casos) | 2/2 | 0/2 |
| Cierres falsos (12 casos) | 1 | 0 |
| Accion correcta (8 casos, dos grupos de campana retenidos) | 4/8 | 6/8 |
| Decision completa con evidencia exacta (8 casos) | 1/8 | 6/8 |
| Preferencia de la plataforma Adaption | 72 % | 28 % |

Advertencias del autor sobre estas cifras: las etiquetas no tienen revision humana independiente, una busqueda retrospectiva solo por historial obtiene 11/12 acciones, un diagnostico separado de dos casos fallo ambos contactos requeridos y una variante de prompt del base obtuvo 4/8 en la metrica estricta. Los resultados no establecen generalizacion.

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra medida. Con el base Qwen3.5-4B en BF16 se requieren aproximadamente 8-9 GB de VRAM; en Q4_K_M puede operar en torno a 3-4 GB. El adaptador FP32 anade una cantidad marginal (repositorio de 0,4 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, caben en RTX 4090, A100 40/80 GB y H100; en consumer GPU de 8 GB con cuantizacion Q4.
- Cabe en GPU de consumo: si, con el base cuantizado a Q4 (segun el propio autor, la comparativa local se ejecuto con Q4_K_M).
- Opciones de despliegue: transformers + peft (`PeftModel.from_pretrained(...).merge_and_unload()`), y conversion a GGUF para llama.cpp/Ollama (realizada por el autor). vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores LoRA especializados en recall follow-up en la informacion proporcionada. La unica comparativa disponible es frente al modelo base:

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnSriv548/adaption_product_recall_followup | LoRA sobre 4B | No disponible | 12/12 acciones, 11/12 decision+evidencia (12 casos); 6/8 y 6/8 (8 casos); 28 % en preferencia de plataforma | other | Hugging Face (62 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 7/12 acciones, 2/12 decision+evidencia (12 casos); 4/8 y 1/8 (8 casos); 72 % en preferencia de plataforma | No disponible en la informacion | Hugging Face (modelo publico) |

## Limitaciones y advertencias

- Los resultados provienen de muestras muy pequenas (8 y 12 casos) con etiquetas sin revision humana independiente; el propio autor indica que no establecen generalizacion.
- La evaluacion de preferencia de la plataforma Adaption favorece al modelo base (72 % frente a 28 %), lo que sugiere que fuera de la tarea estricta el adaptador puede degradar el comportamiento general del base.
- Una busqueda retrospectiva usando solo el historial obtiene 11/12 acciones, lo que plantea dudas sobre cuanto de la mejora depende realmente de la comprension de los pasajes normativos frente a la simple lectura del historial.
- Un diagnostico separado de dos casos fallo ambos contactos requeridos; la deteccion de contactos requeridos no es fiable.
- La sensibilidad al prompt es alta: otra variante de prompt del base puntuo 4/8 en la metrica estricta.
- La conversion a GGUF usada en la comparativa local no tiene paridad numerica establecida con el export PEFT original.
- La exportacion de plataforma no fija una revision concreta del modelo base Qwen3.5-4B, lo que compromete la reproducibilidad exacta.
- Solo soporta ingles; aplicaciones en espanol requeririan evaluacion adicional.
- Licencia "other" sin terminos detallados en la informacion disponible: antes de cualquier uso comercial es obligatorio revisar los terminos exactos del repositorio y la licencia del modelo base.
- Riesgo de alucinacion inherente a la generacion de IDs de pasaje y decisiones administrativas: requiere validacion automatica de los IDs frente al corpus y revision humana en entornos regulados.
- El directorio de validacion de plantillas repite historiales de entrenamiento y no debe usarse como resultado independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AnSriv548/adaption_product_recall_followup
- Dataset en Kaggle: https://www.kaggle.com/datasets/ananay2005srivastava/adaption-product-recall-followup
- Adaption / AutoScientist: https://adaptionlabs.ai
- Nota detallada de benchmark (referenciada en la model card): dec17-benchmark-note.md
- Registro de recuperacion post-entrenamiento (referenciado en la model card): pilot/research/post-training-recovery.md
