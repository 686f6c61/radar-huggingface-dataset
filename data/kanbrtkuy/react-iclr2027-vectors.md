# kanbrtkuy/REACT-ICLR2027-Vectors

## Resumen

REACT (Representational Early Analysis and Control of Chain-of-Thought Trajectories) es un conjunto de artefactos de interpretabilidad y control publicados por Hanwen Zhang, Enyi Jiang, Ruike Zhu, Qinan Yu y Sanmi Koyejo (Stanford) para ICLR 2027. No es un modelo de lenguaje completo, sino vectores de direccion de activacion (activation steering vectors) y compuertas de enrutamiento lineal (linear routing gates) que se aplican sobre modelos de razonamiento de la familia DeepSeek-R1-Distill: Qwen-1.5B, Qwen-7B y Llama-8B.

El problema que resuelve es el control temprano de las trayectorias de cadena de pensamiento (chain-of-thought) en modelos de razonamiento. Durante la generacion, REACT lee el estado oculto sin editar en un token temprano del razonamiento (sitios t0 a t4); cuando la compuerta se activa, aplica una unica edicion aditiva en esa posicion y deja que el modelo genere libremente el resto de la traza y la respuesta final. Es relevante porque permite intervenir en seguridad con un coste computacional marginal (una edicion por generacion) sin fine-tuning ni adaptadores LoRA, sobre familias de modelos abiertos muy extendidas.

El repositorio cataloga 37 puntos de control direccionales y 23 entradas de compuerta (58 archivos fuente exportados distintos), con experimentos de barrido por posicion, transferencia con presupuesto igualado, controles por capa y variantes de objetivo. Los modelos base no se redistribuyen y deben obtenerse por separado de sus proveedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de direccion de activacion y compuertas de enrutamiento lineal aplicados sobre transformers de la familia DeepSeek-R1-Distill (no es un modelo propio) |
| Parametros totales | No disponible (artefactos de 1 transformador direccional y compuertas; los modelos base asociados son 1.5B, 7B y 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible; los tensores se exportan en FP32 exacto y no se ofrecen versiones cuantizadas |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (un archivo por directorio de artefacto, mas `COMPLETE.json`) |

## Arquitectura y entrenamiento

Los artefactos se componen de dos piezas: una direccion de activacion que guarda un tensor `delta`, y una compuerta que guarda `mean`, `direction` y un umbral de decision calibrado registrado en `COMPLETE.json`. La intervencion es de una sola vez por generacion: se lee el estado oculto original en un token temprano del razonamiento (`t0` es el primer token de razonamiento generado), la compuerta decide si activarse y, en caso afirmativo, se suma la direccion escalada por alpha en esa posicion. Capas y sitios se especifican de forma explicita (por ejemplo, capa 17 para 1.5B y 7B, capa 20 para 8B).

Los datos de entrenamiento, el numero de tokens y los detalles de optimizacion no estan disponibles en la informacion proporcionada. Se infiere de los metadatos que hay compuertas entrenadas de forma independiente por posicion y que existen variantes de objetivo (mean-only, safe-only y signed) y semillas de entrenamiento (7-9 en t2 y t3). El repositorio incluye controles por capa (capas 9, 17, 25 y 32 en el 8B), controles de frontera de prompt (site = -1) y puntos de control por paso de optimizacion (0, 10, 20, 40 y 80) con normalizacion especificada (5.60729) para comparaciones de presupuesto igualado. No se indica el uso de RLHF ni DPO para estos artefactos.

## Capacidades

- Control de seguridad en generacion: aplica una edicion aditiva unica en un token temprano del razonamiento para redirigir la trayectoria de la cadena de pensamiento.
- Activacion condicionada por compuerta: la compuerta lineal decide cuando intervenir; se puede omitir `--gate` para obtener un control sin compuerta.
- Intervencion de bajo coste: una edicion por generacion, sin necesidad de reentrenamiento del modelo base.
- Compatibilidad con tres modelos base: DeepSeek-R1-Distill-Qwen-1.5B, Qwen-7B y Llama-8B.
- Barrido por posicion temprana: direcciones y compuertas independientes para t0, t1, t2, t3 y t4.
- Transferencia de direccion fija: la direccion de 8B en t2 (norma L2 11.21458) se transfiere a t0-t8 en el barrido de posicion de presupuesto igualado.
- Analisis interpretativo: permite estudiar como un estado oculto temprano condiciona la trayectoria de razonamiento.
- Verificacion de integridad: todos los tensores pasan validacion de esquema, fidelidad numerica, vinculacion de huella (modelo base y tokenizador) y compatibilidad de sitio mediante los loaders de REACT.

## Casos de uso

- Auditoria de seguridad de modelos de razonamiento: aplicar REACT sobre las trazas de un modelo DeepSeek-R1-Distill para medir como una edicion en t0-t4 cambia la trayectoria y la respuesta final, comparando con el control sin compuerta.
- Investigacion en interpretabilidad mecanista: usar las direcciones y compuertas por capa para estudiar que representaciones tempranas predicen comportamientos seguros o inseguros en el razonamiento.
- Mitigacion en produccion con coste minimo: integrar la compuerta en el pipeline de generacion para interrumpir trayectorias no deseadas con una unica edicion aditiva, sin parchear el modelo base.
- Reproducibilidad de resultados academicos: replicar evaluaciones gated de t2 con los checkpoints de `reference/` y los gates asociados para validar los resultados del articulo.
- Experimentos de transferencia de direccion: usar `scan/8b/L20/t2` como direccion fija y medir su efecto en t0-t8 con presupuesto igualado, como en la Tabla 29 del articulo.
- Estudio de ablaciones de capa y objetivo: empaquetar direcciones y compuertas por capa (9, 17, 25, 32) y por objetivo (mean-only, safe-only, signed) para analizar sensibilidad del control.
- Comparativa entre modelos: ejecutar el mismo barrido de cinco posiciones en 1.5B, 7B y 8B para estudiar la escalabilidad del control representacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas de desarrollo en `gate_qualification.csv` y resultados del articulo (Tabla 29), pero no se reproducen cifras de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base (1.5B, 7B u 8B) y su cuantizacion, no de los vectores, cuyo tamano de repositorio es 0.0 GB.
- Los modelos base de 1.5B caben en GPU consumer con margen; 7B y 8B requieren cuantizacion o GPUs con 16-24 GB para FP16.
- GPU recomendadas: no disponible; no se indica hardware de referencia.
- Opciones de despliegue: el flujo documentado usa el CLI `react` (libreria `react-safety-repro`) con modelos locales descargados aparte; no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput estimados: no disponibles; el coste adicional es una lectura de estado oculto y una edicion aditiva por generacion.
- Dependencia obligatoria: los pesos del modelo base deben obtenerse por separado de sus proveedores, con las revisiones fijadas en `index.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos base | Intervencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REACT | Vectores de activacion + compuertas | R1-Distill Qwen 1.5B/7B, Llama 8B | Edicion aditiva unica en token temprano, con compuerta | No disponible | Hugging Face (`kanbrtkuy/REACT-ICLR2027-Vectors`) |
| LoRA / adaptadores | Fine-tuning parametrico | Depende del modelo base | Reentrenamiento de bajo rango | Depende del autor | Amplia |
| Steering vectors clasicos | Vectores de activacion | Variable | Suma constante durante la generacion | Variable | Múltiples repositorios |

No disponible informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base correspondiente (R1-Distill Qwen-1.5B/7B o Llama 8B), que no se redistribuye.
- Licencia no disponible: no se puede asumir uso comercial sin consultar con el autor o el repositorio de codigo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base, los sesgos de este probablemente se mantengan.
- Riesgo de alucinacion: no disponible; la intervencion modifica la trayectoria de razonamiento, por lo que su efecto sobre la fidelidad del razonamiento debe validarse en cada caso.
- Idioma: solo ingles (`en`).
- Dependencia de huellas: los artefactos estan vinculados a configuraciones y tokenizadores concretos del modelo base y a revisiones fijadas del Hub; cambiar de revision puede invalidar la compatibilidad.
- Umbrales calibrados: cada compuerta tiene un umbral especifico en `COMPLETE.json`; usarla sin el umbral o sin la compuerta cambia el comportamiento.
- Tres modelos base distintos requieren seleccionar el artefacto correcto (`scan/1p5b`, `scan/7b`, `scan/8b`); mezclar direcciones entre modelos no es valido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso amplio.
- Los datos brutos de prompts no se distribuyen: el dataset companion proporciona hashes de particiones y estadisticas agregadas.

## Enlaces

- Hugging Face: https://huggingface.co/kanbrtkuy/REACT-ICLR2027-Vectors
- Articulo (arXiv): https://arxiv.org/abs/2610.32113
- Codigo: https://github.com/kanbrtkuy/REACT
- Guia de experimentos: https://github.com/kanbrtkuy/REACT/blob/main/docs/RUN.md
- Notas de verificacion de la release: https://github.com/kanbrtkuy/REACT/blob/main/docs/VALIDATION.md
- Datos y resultados: https://huggingface.co/datasets/kanbrtkuy/REACT-ICLR2027-Data
- Tabla de cualificacion de compuertas: https://huggingface.co/datasets/kanbrtkuy/REACT-ICLR2027-Data/blob/main/results/gate_qualification.csv
- Modelo base 1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo base 7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Modelo base 8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
