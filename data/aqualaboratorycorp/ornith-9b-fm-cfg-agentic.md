# AquaLaboratoryCorp/ornith-9b-fm-cfg-agentic

## Resumen

Ornith-9b-fm-cfg-agentic es un repositorio de AquaLaboratoryCorp que contiene codigo para inicializar y reentrenar un modelo hibrido de expertos Rectified Flow (Flow Matching) sobre los pesos ya entrenados de ornith-ai/Ornith-1.5-9B. No se trata, por lo tanto, de un checkpoint con pesos publicados en el propio repositorio, sino de un kit de entrenamiento y evaluacion que permite montar adaptadores de tipo Flow Matching sobre la arquitectura base Qwen3.5.

La arquitectura subyacente hereda de Qwen3.5: 32 capas, con 24 bloques GatedDeltaNet (atencion lineal de estado recurrente) y 8 bloques GatedAttention, hidden_size de 4096 e intermediate_size de 12288. El modelo opera en el espacio latente de un autoencoder CALM congelado con K=4 y d=128, integrando una trayectoria x_t = (1-t)x_0 + t·x_1 para t en [0,001, 0,999], con muestreo Logit-Normal(0, 1) y resolutor RK2 de Heun.

El repositorio es relevante ahora porque propone una via de adaptacion hibrida (SSM y atencion clasica) en la que solo se entrena el denoising Rectified Flow sobre representaciones latentes congeladas, lo cual reduce el coste de computo y memoria frente a un reentrenamiento completo, aunque la informacion disponible sobre el estado de los pesos finales y la licencia es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen3.5: 32 capas (24 x GatedDeltaNet + 8 x GatedAttention), denoising Rectified Flow sobre CALM latente (K=4, d=128) |
| Parametros totales | 9B (nombre del modelo base; no se detalla el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (cargador mmap sobre ornith-ai/Ornith-1.5-9B) |

## Arquitectura y entrenamiento

El modelo combina dos mecanismos de mezcla por capa: 24 blocos GatedDeltaNet, que implementan una actualizacion de estado delta-rule lineal que sustituye a la atencion cuadratica en la mayoria de capas, y 8 blocos GatedAttention con atencion clasica. Este reparto 24:8 reduce el coste de computo y las needs de KV cache respecto a un transformer puro de 32 capas, manteniendo hidden_size=4096 e intermediate_size=12288.

Sobre la representacion producida por el backbone se inserta un denoiser de Rectified Flow que trabaja en el espacio latente de CALM-Autoencoder (configuracion K=4, d=128), con el autoencoder congelado. La trayectoria se parametriza como x_t = (1-t)·x_0 + t·x_1 para t en [0,001, 0,999]; el muestreo de t sigue una Logit-Normal(0, 1) y la integracion ODE se realiza mediante el solucionador RK2 de Heun (tambien se soporta Euler). El entrenamiento se organiza con kd (knowledge distillation) opcional desde un profesor NemoChonk (--kd > 0), esquema de datos PackedCache (schema=6), comandos `probe`, `train`, `validate` y `evaluate`, y un reparto de pesos que en `ornith_init.py` convierte `RMSNormGated` para alinear el modelo base con el denoiser.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto basada en el backbone Qwen3.5/Ornith-1.5-9B con denoising tipo Flow Matching.
- Razonamiento multi-paso y uso como agente segun indica el sufijo "agentic" del repositorio (no disponible la descripcion detallada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el model card esta redactado en ruso e ingles sin declarar idiomas soportados.
- Capacidad de muestreo latente por ODE (Heun/Euler) con log-probabilidad configurable.
- Extraccion opcional de estados ocultos del profesor para destilacion (kd_teacher.py).

## Casos de uso

- Investigacion sobre adaptacion Flow Matching en modelos SSM: el repositorio permite reproducir el pipeline de inicializacion y reentrenamiento de expertos Rectified Flow sobre pesos Qwen3.5/Ornith-1.5-9B, adecuado para experimentos academicos por su soporte de tests numéricos (test_hybrid.py) y validacion de configuracion.
- Prototipado de agentes en entornos de investigacion: el sufijo agentic apunta a entornos de razonamiento multi-paso; el modelo puede usarse como base para construir agentes siempre que el modelo base lo permita.
- Destilacion de conocimiento desde un profesor NemoChonk: el modulo kd_teacher.py permite recoger estados ocultos y usarlos para --kd > 0 en la fase de entrenamiento.
- Generacion de codigo y tareas de razonamiento: si el backbone Qwen3.5 mantiene las capacidades de la familia Qwen, el modelo puede integrarse en pipelines de generacion asistida; requiere verificacion empirica.
- Evaluacion de decodificadores ODE en modelos hibridos: los modos heun/euler y la integracion RK2 permiten comparar calidad y coste computacional frente a decodificacion autorregresiva.
- Fine-tuning sobre datos de dominio propio: train_hybrid.py con PackedCache (schema=6) facilita entrenamiento sobre conjuntos empaquetados, util para adaptar el modelo a un dominio especifico con recursos limitados al congelar el autoencoder CALM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; como referencia orientativa, un modelo de 9B en precision bf16 requiere aproximadamente 18 GB de pesos, mas overhead de activaciones y KV cache. No se ha publicado cuantizacion en el repositorio, por lo que este calculo no se puede confirmar.
- GPU recomendadas: no disponible. Por tamano, un 9B cabria en GPUs de 24 GB (RTX 4090, A10) en bf16 con margen limitado, y con mayor holgura en A100 40/80 GB o H100; la informacion proporcionada no lo confirma.
- Cabe en consumer GPU: no confirmado; el tamano 9B sugiere que si en RTX 4090, pero no hay ejecucion publicada.
- Opciones de despliegue: el repositorio no incluye servidor de inferencia (vLLM, TGI, Ollama, llama.cpp); proporciona scripts propios (`train_hybrid.py`, `probe`, `sample`, `evaluate`). No se indica soporte GGUF.
- Latencia y throughput: no disponibles.
- Otros recursos: el pipeline de entrenamiento con FLA (--fla en bootstrap_hybrid.py) y PackedCache sugiere requerimientos de memoria adicionales no cuantificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AquaLaboratoryCorp/ornith-9b-fm-cfg-agentic | 9B (base) | no disponible | no disponible | Repositorio de codigo en HF, 0 descargas |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | no disponible | Pesos base referenciados por este repo |
| Qwen3.5 (familia) | variable | no disponible | no disponible | Arquitectura referenciada, sin datos en la busqueda |
| CALM-Autoencoder (cccczshao/CALM-Autoencoder) | no disponible | no disponible | no disponible | Referenciado como componente congelado |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas del mismo tamano o tarea.

## Limitaciones y advertencias

- Licencia: no declarada en el repositorio; antes de cualquier uso comercial hay que verificar la licencia de ornith-ai/Ornith-1.5-9B y de CALM-Autoencoder, que son componentes obligatorios.
- Disponibilidad de pesos: el repositorio contiene codigo de entrenamiento e inicializacion; no se confirma la publicacion del checkpoint resultante, por lo que no se puede usar el modelo tal cual sin ejecutar el pipeline sobre los pesos base.
- Idioma y sesgos: no hay informacion sobre idiomas soportados, sesgos ni tasas de alucinacion.
- Contexto: la longitud de ventana no se especifica; no se debe asumir contexto largo sin verificar en el modelo base.
- Riesgo de alucinacion: no evaluado; en tareas de agentes y razonamiento conviene aplicar validacion estructurada.
- Caveats de produccion: el muestreo ODE (heun/euler) y la parametrizacion t en [0,001, 0,999] requieren calibracion de numero de pasos; el repositorio esta orientado a investigacion (tests unitarios, notebook Molab) y no incluye servicios de inferencia maduros.
- Observaciones del repositorio: 0 descargas y 0 likes en el momento de la consulta; el creador lo publico el 24 de diciembre de 2026, por lo que el soporte de la comunidad es nulo y el nivel de madurez es bajo.
- El model card esta en ruso; la traduccion a castellano puede perder matices en los comandos y en la descripcion de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AquaLaboratoryCorp/ornith-9b-fm-cfg-agentic
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Autoencoder CALM: https://huggingface.co/cccczshao/CALM-Autoencoder
- Archivo de documentacion interna citado: ./HYBRID.md (en el repositorio)
- Notebook: ./hybrid_notebook.py (en el repositorio)
