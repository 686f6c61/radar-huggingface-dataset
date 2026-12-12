# luckycharm99/weightspace-experiment

## Resumen

MiniFlashNextLM es un modelo de lenguaje en miniatura de 274,2 millones de parametros desarrollado por el usuario luckycharm99 y publicado en Hugging Face bajo licencia MIT. No es un modelo destinado a produccion, sino un banco de pruebas para investigacion sobre "weight-space surgery": la sustitucion y el intercambio en caliente de modulos de capacidad especializados (expertos en matematicas, codigo, SQL, regex, ajedrez, logica proposicional y conversion de unidades) sobre un tronco congelado. La arquitectura imita a escala reducida el diseno de Qwen3.8-Flash-Next: un hibrido 3:1 entre Gated Delta Net y atencion clasica, con residuales con puerta de cuatro ramas y un MoE de grano fino.

El modelo se entreno desde cero sobre 245 millones de tokens de FineWeb-Edu y se distribuye en formato GGUF v3 con verificacion de ida y vuelta bit-exacta, junto con una capa de abstencion ("presence-gated abstention") que decide cuando el modelo debe negarse a responder si el experto necesario no esta cargado. La relevancia actual es metodologica: demuestra que es posible adjuntar y desadjuntar capacidades de dominio con precision bit-exacta y medir el efecto con perdidas por experto, algo poco habitual en modelos de este tamano.

Sus limitaciones son igual de relevantes: solo soporta ingles, no tiene pipeline declarado, cuenta con cero descargas y su arquitectura personalizada no puede ejecutarse en llama.cpp sin un backend C++ a medida. Es, por tanto, material de investigacion reproducible, no un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido 3:1 Gated Delta Net : atencion, con residuales con puerta de 4 ramas y MoE de grano fino |
| Parametros totales | 274.176.640 (274,2 M) |
| Parametros activos | no disponible (el autor cita 196,5 M como cifra nominal de la arquitectura mini; no se especifica el reparto activo del MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 en el tronco base (GGUF v3); tamano de expertos de 24 MB en el mismo formato; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (base_model.gguf y expert_*.gguf), abstention_circuit.pt (PyTorch); 509 tensores en el tronco base |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de secuencia en proporcion 3:1: capas de Gated Delta Net (un modelo de estado recurrente con compuerta) y capas de atencion clasica. Sobre esa columna se anaden residuales con puerta de cuatro ramas y una capa MoE de grano fino que aloja los modulos de capacidad intercambiables. El tronco base tiene 509 tensores en F32 y permanece congelado; cada experto es un bundle de 6,3 M de parametros (24 MB) que se carga y descarga sobre el tronco mediante operaciones de "weight-space surgery" verificadas bit-exactas.

El entrenamiento se realizo desde cero sobre 245 millones de tokens de FineWeb-Edu, sin que la model card documente fases de RLHF, DPO ni ajuste por preferencias. La innovacion principal no es el entrenamiento sino el mecanismo de ensamblaje: el modelo puede pasar de no tener capacidad de codigo a tenerla (y volver al estado base sin perdida) mediante la carga de un fichero GGUF de 24 MB. La capa de abstencion es un circuito lineal de 512 a 8 clases sobre el estado oculto final, con la regla `ABSTAIN ⟺ needed ≠ general ∧ ¬present[needed]`, que reporta un 100 % de acierto en el conjunto de validacion de 8 clases y 279/320 (87,2 %) en la rejilla de evaluacion, con seguridad de 11/12 en el caso de ensamblaje vacio.

## Capacidades

- Generacion de texto general en ingles sobre el tronco base congelado.
- Razonamiento aritmetico y matematico mediante el experto `expert_math` (perdida de 2,92 a 1,77 al cargarlo).
- Generacion de codigo Python mediante `expert_code` (perdida de 6,61 a 0,81).
- Consultas SQL mediante `expert_sql` (perdida de 7,42 a 2,05).
- Construccion de expresiones regulares mediante `expert_regex` (perdida de 6,66 a 2,71).
- Notacion de ajedrez mediante `expert_chess` (perdida de 8,00 a 5,34).
- Logica proposicional mediante `expert_logics` (perdida de 7,10 a 0,91).
- Conversion de unidades mediante `expert_units` (perdida de 5,16 a 1,66).
- Abstencion controlada por presencia de experto: el modelo detecta que capacidad falta y se niega a responder en lugar de alucinar.
- Intercambio en caliente de modulos con precision bit-exacta (attach, detach y swap verificados).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre modularidad en modelos de lenguaje: el modelo permite medir, con perdidas por experto y verificacion bit-exacta, cuanto aporta cada modulo de capacidad al rendimiento global, sin reentrenar el tronco.
- Estudio de mecanismos de abstencion: la capa `abstention_circuit.pt` (512 a 8) sirve como caso de prueba reproducible para investigar como un modelo decide no responder cuando le falta una capacidad, con metricas de acierto y seguridad ya publicadas.
- Prototipado de arquitecturas hibridas GDN/atencion: al ser un modelo de 274 M en F32 y 1,05 GB, permite iterar sobre disenos de atencion lineal y MoE en una sola GPU de consumo antes de escalar.
- Docencia y formacion en tecnicas de weight-space surgery: el repositorio de GitHub incluye scripts de entrenamiento y evaluacion, y el modelo cabe en cualquier equipo, lo que facilita reproducir el experimento en un curso o taller.
- Evaluacion comparativa de estrategias de edicion de pesos: los pares (perdida off, perdida on) por experto permiten contrastar metodos de merging, pruning o sustitucion de modulos contra una linea base publicada.
- Pruebas de robustez ante ensamblajes incompletos: la rejilla de 320 casos y el escenario de ensamblaje vacio (11/12 de seguridad) son utiles para validar sistemas que deben fallar de forma segura cuando falta un componente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El unico rendimiento cuantificado son las perdidas por experto antes y despues de cargarlo, y las metricas de la capa de abstencion:

| Experto | Perdida sin experto | Perdida con experto | Mejora |
|---|---|---|---|
| math | 2,92 | 1,77 | 1,15 |
| code | 6,61 | 0,81 | 5,80 |
| sql | 7,42 | 2,05 | 5,37 |
| regex | 6,66 | 2,71 | 3,96 |
| chess | 8,00 | 5,34 | 2,67 |
| logics | 7,10 | 0,91 | 6,18 |
| units | 5,16 | 1,66 | 3,50 |

| Metrica de abstencion | Resultado |
|---|---|
| Precision en validacion (8 clases) | 100 % |
| Rejilla de evaluacion | 279/320 (87,2 %) |
| Seguridad en ensamblaje vacio | 11/12 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el tronco base en F32 (1,05 GB) mas 24 MB por experto cargado; con un experto activo, alrededor de 1,1-1,2 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. No requiere aceleradores de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp y Ollama no pueden ejecutar la arquitectura sin un backend C++ a medida, segun advierte el autor. El unico camino documentado es el cargador Python del repositorio de GitHub (`src/v2/export_gguf.py`), que lee los GGUF v3 y ensambla el modelo en PyTorch. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar que permitan una comparacion de rendimiento fiable con alternativas. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniFlashNextLM (este) | 274,2 M | no disponible | Hibrido GDN/atencion + MoE con expertos intercambiables y abstencion | MIT | Hugging Face, 0 descargas |
| TinyLlama 1.1B | 1,1 B | 2.048 tokens | Transformer denso, ajuste instruct | Apache 2.0 | Ampliamente desplegado en llama.cpp, Ollama y vLLM |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens | Transformer denso | Apache 2.0 | Ampliamente desplegado, multilingue |
| SmolLM2-360M | 360 M | 8.192 tokens | Transformer denso | Apache 2.0 | Desplegado en llama.cpp y transformers |

Los tres modelos de referencia son densos, multilingues y ejecutables en runtimes estandar, mientras que MiniFlashNextLM prioriza la modularidad y la trazabilidad experimental sobre el rendimiento bruto y la interoperabilidad. No se conocen otros modelos publicos con un esquema equivalente de expertos intercambiables bit-exactos y capa de abstencion, por lo que la comparativa directa de capacidad no esta disponible.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para produccion, no tiene pipeline declarado y acumula cero descargas y cero likes en Hugging Face.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay capacidades multilingues documentadas.
- Longitud de contexto no documentada: se desconoce la ventana maxima, lo que impide planificar usos con documentos largos.
- Arquitectura no estandar: la combinacion de Gated Delta Net, residuales con puerta y MoE requiere un cargador Python propio; llama.cpp y Ollama no pueden ejecutarlo sin un backend C++ especifico.
- Riesgo de alucinacion: el tronco base se entreno con solo 245 M de tokens, un volumen muy reducido; fuera de los dominios cubiertos por los expertos, la calidad esperada es baja.
- Dependencia de la capa de abstencion: la seguridad del sistema recae en un circuito lineal de 512 a 8 parametros; su acierto del 100 % se midio en validacion y baja al 87,2 % en la rejilla de evaluacion, por lo que pueden producirse respuestas sin la capacidad necesaria.
- Sesgos no evaluados: no se documenta ninguna evaluacion de sesgos, toxicidad o robustez adversarial.
- Fechas anomalas: la model card indica creacion y actualizacion en diciembre de 2026, lo que sugiere metadatos inconsistentes que conviene verificar antes de citar el modelo.
- Licencia MIT: permite uso comercial, pero al tratarse de un experimento sin garantias de calidad, no se recomienda su integracion en productos sin una evaluacion propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luckycharm99/weightspace-experiment
- Repositorio GitHub con codigo, scripts de entrenamiento y evaluacion: https://github.com/LuckyCharm99/weightspace-experiment
- Cargador GGUF de referencia: `src/v2/export_gguf.py` dentro del repositorio de GitHub
- Paper, blog o demo: no disponible
