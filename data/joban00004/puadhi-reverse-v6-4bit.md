# joban00004/puadhi-reverse-v6-4bit

## Resumen

Puadhi-reverse-v6-4bit es un modelo de traduccion automatica derivado de Qwen3-4B-Instruct-2507, ajustado por el usuario joban00004 para la tarea concreta de traducir punyabi estandar (Gurmukhi) a puadhi, una variedad dialectal del punyabi. El modelo se distribuye ya cuantizado en 4 bits con cuantizacion afina (affine) y tamano de grupo 64, en formato compatible con MLX LM, la libreria de Apple para ejecutar modelos en silicio de la compania (chips M-series). Cuenta con 4.022.468.096 parametros y un repositorio de 2,3 GB.

Se trata de un ajuste fino de proposito muy especifico: no es un modelo generalista, sino una herramienta de traduccion de un solo par de lenguas y una sola direccion. La model card indica que el checkpoint seleccionado es el de la epoca 2 y que el chrF++ de desarrollo antes de la cuantizacion fue de 78,89 sobre 80 referencias borrador empleadas para la seleccion, si bien la propia autoria advierte que no se ha medido la precision de traduccion de forma independiente.

Su relevancia es limitada y muy niche: cubre una direccion (estandar a dialecto) que los modelos multilingues genericos rara vez tratan con calidad, y lo hace en un formato ligero que cabe en equipos Apple consumer. Ahora bien, con cero descargas, cero likes, licencia no declarada y sin evaluacion independiente, debe tratarse como un experimento reproducible mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507), ajuste fino supervisado para traduccion |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero la model card no lo declara para este ajuste) |
| Tipos de cuantizacion | 4 bits affine, group size 64 (unico formato publicado) |
| Idiomas soportados | pa (punyabi); direccion estandar a puadhi |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros, y se ha sometido a un ajuste fino supervisado para una tarea de traduccion secuencial. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO; unicamente menciona que se emplearon 80 referencias borrador para seleccionar el checkpoint y que se escogio la epoca 2.

La innovacion tecnica destacable no esta en la arquitectura, sino en el pipeline de despliegue: la cuantizacion affine de 4 bits con grupo de 64 reduce el peso a 2,3 GB y permite ejecutar el modelo con MLX LM en hardware Apple. La revision base sobre la que se construyo es cdbee75f17c01a7cc42f958dc650907174af0554. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido especificos de este ajuste.

## Capacidades

- Traduccion de punyabi estandar escrito en Gurmukhi a la variedad dialectal puadhi.
- Generacion de texto en el dominio restringido de la traduccion; no se documentan capacidades generalistas conservadas tras el ajuste.
- Soporte de tool calling / function calling: no disponible (no declarado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: limitadas a punyabi; no se declaran otros idiomas.
- Capacidad especial: ninguna declarada (sin vision, audio ni modo think documentado para este ajuste).
- Ejecucion nativa en MLX LM sobre chips Apple.

## Casos de uso

- Traduccion de documentos comunitarios al puadhi: digitalizacion de material civico, religioso o educativo escrito en punyabi estandar y su adaptacion al dialecto puadhi para publicos locales, aprovechando que el modelo esta especializado en ese par concreto.
- Localizacion de contenidos para medios regionales: adaptacion de articulos o guiones redactados en punyabi estandar a puadhi para radios y publicaciones del Punjab que emplean la variedad dialectal.
- Preservacion linguistica: generacion de corpus paralelos estandar-puadhi para proyectos de documentacion del dialecto, con revision humana posterior dado que la precision no esta validada de forma independiente.
- Prototipado en equipos Apple: pruebas de concepto de traduccion dialectal en un Mac con MLX LM, sin necesidad de GPU dedicada, gracias a los 2,3 GB del checkpoint cuantizado.
- Investigacion en traduccion de variedades de bajos recursos: uso como linea base reproducible (epoca 2, chrF++ 78,89 en desarrollo) para comparar con otros ajustes del mismo modelo base.
- Herramienta auxiliar para traductores humanos: sugerencias de traduccion al puadhi que el profesional revisa y corrige, adecuado por el bajo coste de despliegue y el caracter acotado de la tarea.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| chrF++ (desarrollo, pre-cuantizacion) | 78,89 | Sobre 80 referencias borrador usadas para seleccionar el checkpoint; no es una evaluacion independiente |
| Precision de traduccion independiente | no disponible | La propia model card indica que no se ha medido |
| MMLU, HumanEval, GSM8K u otros | no disponible | No se han publicado resultados en la informacion disponible |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en disco: aproximadamente 2,3 GB para el checkpoint 4-bit publicado, segun el tamano del repositorio.
- Memoria unificada recomendada: al menos 4-6 GB libres para cargar el modelo y el tokenizador con MLX LM, dejando margen para el contexto.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips Apple M1, M2, M3 o M4 (y variantes Pro, Max y Ultra). No es directamente compatible con CUDA sin conversion previa.
- Cabe en GPU consumer: si, en cualquier Mac con silicio Apple y memoria unificada suficiente; en el ecosistema NVIDIA haria falta reconvertir los pesos a un formato como GGUF o safetensors estandar.
- Opciones de despliegue: MLX LM (libreria declarada). Para otros entornos habria que reconvertir el modelo base y reaplicar el ajuste o convertir los pesos, algo no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| puadhi-reverse-v6-4bit | 4,02 B | no disponible | Traduccion pa estandar a puadhi, MLX 4-bit | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | contexto largo declarado por Qwen (consultar model card original) | Modelo generalista multilingue e instruct | licencia de Qwen (consultar) | Ampliamente disponible |
| Modelos de traduccion multilingues genericos (p. ej. NLLB o M2M) | variable | variable | Traduccion multilingue general, sin dialecto puadhi especifico | variable | Ampliamente disponibles |

La comparacion directa con alternativas especializadas en puadhi no esta disponible: no se conocen en la informacion proporcionada otros ajustes publicos para este par dialectal con los que contrastar parametros y rendimiento.

## Limitaciones y advertencias

- La precision de traduccion no se ha medido de forma independiente; el unico dato (chrF++ 78,89) proviene de 80 referencias borrador usadas para elegir el checkpoint, lo que introduce sesgo de seleccion.
- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor; el modelo base Qwen3-4B-Instruct-2507 tiene sus propias condiciones que deben respetarse.
- Cero descargas y cero likes: no hay evidencia de uso en comunidad ni validacion externa.
- Formato exclusivo MLX: no es desplegable directamente en CUDA, vLLM, llama.cpp ni TGI sin conversion, y el autor no documenta el procedimiento.
- Ambito muy restringido: solo traduce en una direccion (estandar a puadhi) y solo en punyabi; no debe esperarse calidad en otras lenguas ni en traduccion inversa.
- Riesgo de alucinacion y de deriva dialectal: al ser un ajuste fino sobre un modelo instruct, puede generar contenido no presente en el original o mezclar registros.
- Sin informacion sobre sesgos, datos de entrenamiento ni composicion del corpus, lo que impide auditar su comportamiento en dominios sensibles.
- Contexto maximo no declarado para este ajuste: conviene limitar la longitud de entrada en produccion hasta verificar el comportamiento real.
- Fecha de creacion del repositorio posterior a la fecha actual de referencia (2026-12-13): verificar la integridad y procedencia del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joban00004/puadhi-reverse-v6-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
