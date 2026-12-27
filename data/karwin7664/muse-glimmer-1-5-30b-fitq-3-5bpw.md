# karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-3.5bpw es un checkpoint cuantizado del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario karwin7664 el 20 de diciembre de 2026. Utiliza el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantizacion con trellis disenado por el ecosistema Xceed/CUDAXceed, que produce archivos `.fitq` deterministas y neutros respecto al hardware: el mismo archivo se ejecuta en CUDA (`sm_70+` en distintas compilaciones) y Apple Metal sin reconversion especifica de arquitectura.

El punto fuerte del checkpoint es su presupuesto de recursos: 3,50 bits por peso y 15,66 GB de pesos empaquetados, con un objetivo declarado de caber en 20 GiB de VRAM con KV cache en cuantizacion q8 y 32k de contexto, tomando como referencia una NVIDIA RTX A4500 (sm_86). Esto lo convierte en una via para ejecutar en GPU de gama profesional de generacion anterior un modelo de la familia 30B con pipeline image-text-to-text (vision-lenguaje) y uso conversacional.

Es relevante ahora porque la mayoria de las opciones para modelos de 30B multimodales en precision cuantizada (GGUF Q4, AWQ, GPTQ) exigen entre 16 y 20 GB y dependen de integraciones especificas de cada runtime; FITQ propone un unico checkpoint portatil y verificado criptograficamente (`fitq verify PASS`) que se ejecuta con los motores propios del ecosistema. Su adopcion es todavia muy incipiente: 142 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivado de meta-models/Muse-Glimmer-1.5-30B, con pipeline image-text-to-text. El autor no documenta la arquitectura interna (transformer denso o MoE) |
| Parametros totales | 2.772.159.744 segun metadatos del Hub (discrepancia evidente con el nombre "30B"; no disponible cual es el conteo real) |
| Parametros activos | No disponible |
| Longitud de contexto | 32k (valor de referencia de la conversion) |
| Tipos de cuantizacion | FITQ 1.0 a 3,50 bpw; KV cache en q8 (referencia); el ecosistema dispone ademas de FITQ-128 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0); el repositorio incluye sumas SHA-256 en `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es que se trata de un checkpoint derivado por cuantizacion del modelo `meta-models/Muse-Glimmer-1.5-30B`, con pipeline `image-text-to-text` y uso conversacional.

La innovacion destacable de esta ficha no esta en el entrenamiento sino en la tecnica de compresion: FITQ 1.0 (Fewest-Instruction Trellis Quantization), una cuantizacion por trellis a 3,50 bits por peso que el autor describe como hardware-neutral. Segun la especificacion FITQ 1.0 enlazada, los checkpoints son deterministas y el mismo archivo `.fitq` funciona en runtimes CUDA (`sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y Apple Metal sin reconvertir; unicamente el presupuesto de VRAM (20 GiB), el contexto (32k) y el tipo de KV (q8) determinan la asignacion de la cuantizacion. La conversion se realizo en "EPYC2 (3x Tesla V100 sm_70)" con el FITQ Model Factory y se verifico con `fitq verify PASS` (SHA-256 `53568e8a86cc1bf7cc6422d3...`).

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte modal de imagen y texto (pipeline `image-text-to-text`).
- Comprension de imagenes acompanadas de instrucciones de texto: el modelo recibe pares imagen-texto como entrada y produce texto.
- Razonamiento y tareas habituales de un modelo conversacional de su tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Contexto de 32k tokens segun la configuracion de referencia de la conversion.
- Ejecucion en un unico checkpoint portable sobre CUDA (desde Volta sm_70) y Apple Metal, mediante los motores del ecosistema CUDAXceed y sus forks por arquitectura.
- Soporte de tool calling, function calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor no declara la lista de idiomas.

## Casos de uso

- Analisis de documentos escaneados en un equipo de sobremesa profesional: con 15,66 GB de pesos y 32k de contexto puede procesar imagenes de facturas, formularios o informes junto a instrucciones textuales en una RTX A4500 de 20 GB, sin necesidad de GPU de centro de datos.
- Asistente conversacional con entrada visual: atencion tecnica en la que el usuario envia capturas de pantalla o fotografias de un producto y el modelo mantiene el hilo durante varios turnos dentro de la ventana de 32k.
- Prototipado de aplicaciones VLM en entornos con hardware heterogeneo: al ser un `.fitq` hardware-neutral, el mismo artefacto se prueba en un V100 (sm_70) del laboratorio y se despliega en un RTX 40 (sm_89) o en un Mac con Metal sin reconversion.
- Clasificacion y descripcion automatizada de imagenes en lotes: generacion de descripciones, etiquetas o extraccion de campos a partir de imagenes, con KV en q8 para contener el consumo memora.
- Despliegue en estaciones de trabajo con presupuesto de VRAM ajustado (20 GiB): frente a un Q4 tradicional de un modelo 30B que puede rondar los 18-20 GB, este checkpoint deja margen para KV cache a 32k y otras utilidades de la GPU.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica sumas SHA-256 y un resultado de verificacion, lo que facilita reproducir el artefacto en experimentos de compresion a 3,5 bpw y compararlo con GGUF o AWQ del mismo modelo base.
- Uso en investigacion academica sobre multimodalidad con licencia Apache-2.0, adaptable a modificaciones y redistribucion sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20 GiB como presupuesto de referencia del autor, con 15,66 GB de pesos a 3,50 bpw, KV cache en q8 y contexto de 32k. Con contextos menores o KV en precision inferior, el consumo baja de esos 20 GiB.
- GPU de referencia: NVIDIA RTX A4500 (20 GB, `sm_86`), citada explicitamente por el autor.
- Cualquier GPU CUDA desde `sm_70` (Volta, V100) hasta `sm_120` (Blackwell) y Apple Metal, segun la especificacion FITQ 1.0, con los forks adecuados del ecosistema CUDAXceed (VoltaXceed, AmpereXceed, AdaXceed, BlackwellXceed, etc.).
- No cabe en GPU de consumo de 8-12 GB en esta configuracion (20 GiB de presupuesto y 15,66 GB solo de pesos). Cabria en una RTX 4090 de 24 GB o RTX 3090 de 24 GB, siempre que el runtime FITQ disponga de soporte para `sm_89`/`sm_86`.
- Opciones de despliegue: motores FITQ del ecosistema CUDAXceed (hub unificado y forks por arquitectura). La model card no menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-3.5bpw (esta ficha) | 2.772.159.744 segun metadatos del Hub (nombre comercial 30B) | 32k | `.fitq` (FITQ 1.0) | Apache-2.0 | Hub de HF, libreria `fitq`; 142 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B segun nombre (no verificado) | No disponible | Original del autor | Apache-2.0 | Hub de HF |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | Equivalentes al base | Segun runtime | GGUF/AWQ/GPTQ | Apache-2.0 | No disponible |

No se dispone de datos de rendimiento comparativo entre esta cuantizacion y alternativas equivalentes del mismo modelo base.

## Limitaciones y advertencias

- La model card no documenta ninguna evaluacion de calidad tras la cuantizacion a 3,50 bpw; no hay datos sobre la degradacion respecto al modelo original.
- Discrepancia de tamano: los metadatos del Hub indican 2.772.159.744 parametros mientras que el nombre del modelo habla de 30B; el conteo real y la arquitectura interna no estan documentados, por lo que conviene verificarlo antes de fijar expectativas de rendimiento.
- La model card del autor esta redactada principalmente en coreano e ingles; no hay informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los terminos del modelo original (`LICENSE`).
- El formato `.fitq` requiere los runtimes propios del ecosistema CUDAXceed; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible, lo que limita su integracion en pilas estandar.
- La cuantizacion fue verificada con `fitq verify PASS`, pero el proceso de conversion se realizo en hardware Volta (3x Tesla V100) y el presupuesto de 20 GiB se calibró para una RTX A4500; el rendimiento real en otras GPU no esta medido.
- La adopcion es muy baja (142 descargas, 0 likes) y el repositorio lleva creado apenas una semana en la fecha de esta ficha; no hay senales de mantenimiento ni de comunidad que lo respalde.
- Algunos enlaces de la model card remiten a organizaciones distintas (`meta-models`, `Morrowmake`, `wjsghk7664`); la procedencia del modelo base conviene contrastarla con la pagina original.

## Enlaces

- [Hugging Face: karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw](https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [CUDAXceed (hub unificado)](https://github.com/wjsghk7664/CUDAXceed)
- [Simulador y configuracion GPU de CUDAXceed](https://wjsghk7664.github.io/CUDAXceed/)
- [Discussions y benchmarks de CUDAXceed](https://github.com/wjsghk7664/CUDAXceed/discussions)
- [Perfil de X de CUDAXceed](https://x.com/CudaXceed)
- [Especificacion FITQ 1.0](https://github.com/Morrowmake/fitq/blob/main/FORMAT.md)
- [fitq-Volta (herramienta de cuantizacion y verificacion)](https://github.com/wjsghk7664/fitq-Volta)
- [AmpereXceed-Dense](https://github.com/wjsghk7664/AmpereXceed-Dense)
- [VoltaXceed-Dense](https://github.com/wjsghk7664/VoltaXceed-Dense)
- [TuringXceed-Dense](https://github.com/wjsghk7664/TuringXceed-Dense)
- [AdaXceed-Dense](https://github.com/wjsghk7664/AdaXceed-Dense)
- [BlackwellXceed-Dense](https://github.com/wjsghk7664/BlackwellXceed-Dense)
- [VoltaXceed](https://github.com/wjsghk7664/VoltaXceed)
- [TuringXceed](https://github.com/wjsghk7664/TuringXceed)
- [AmpereXceed](https://github.com/wjsghk7664/AmpereXceed)
- [AdaXceed](https://github.com/wjsghk7664/AdaXceed)
- [BlackwellXceed](https://github.com/wjsghk7664/BlackwellXceed)
- [Repositorio del autor en el Hub: karwin7664](https://huggingface.co/karwin7664)
