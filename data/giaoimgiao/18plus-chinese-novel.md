# giaoimgiao/18plus-chinese-novel

## Resumen

`giaoimgiao/18plus-chinese-novel` es un adaptador LoRA de PEFT publicado por el usuario giaoimgiao sobre el modelo base `Qwen/Qwen3.8-27B-FP8`. Su objetivo es especializar el modelo en la generacion de aperturas de novelas web chinas (网文), concretamente en la tecnica conocida como "黄金三章" (los tres capitulos dorados), es decir, el arranque de una obra que debe enganchar al lector. El adaptador se entrena con los inicios de 400 novelas de listas de exito, con una longitud media de unos 7000 caracteres por muestra.

La relevancia del proyecto no esta tanto en el rendimiento bruto como en su metodologia de datos: en lugar de entrenar sobre obras completas de autores consagrados, el autor construye pares de pregunta-respuesta donde el campo `user` oculta deliberadamente ciertos patrones narrativos (desarrollo progresivo, confrontacion y humillacion del antagonista, contraste de personajes) para que el modelo los reconstruya en la respuesta. La idea es ensenar al modelo el concepto comercial subyacente y no solo el estilo superficial. El autor documenta tres iteraciones del adaptador, siendo esta la tercera, que corrige problemas de incoherencia de personajes y discontinuidad argumental.

El adaptador se publica bajo licencia Apache 2.0, esta etiquetado para generacion de texto en chino y ocupa 0,9 GB en el repositorio. El nombre del repositorio incluye "18plus", pero la model card no describe contenido explicito ni restricciones de edad; se limita a hablar de escritura creativa y estructura narrativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer Qwen3.8; r=32, alpha=64, 10 clases de target_modules |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B-FP8, no especificada en la ficha) |
| Tipos de cuantizacion | Base en FP8 (FineGrainedFP8); el adaptador se distribuye en safetensors |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se carga en FP8 y se de-cuantiza a bfloat16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre 10 clases de modulos del modelo base Qwen3.8-27B-FP8. No se introduce ninguna arquitectura nueva: se reutiliza el transformer del base y se anaden matrices de bajo rango entrenables. El autor indica que este adaptador se ha entrenado de forma continuada sobre un LoRA previo llamado "黄金三章", con la misma estructura de LoRA y el mismo modelo base.

El conjunto de datos consta de 400 novelas de listas de exito, tomando el inicio de cada obra como texto continuo de unos 10 000 caracteres sin concatenar por capitulos. La distribucion de longitudes va de 3775 a 12 496 caracteres, con mediana de 7041. Los generos cubren mas de 20 categorias, con predominio de fantasia oriental (34), romance empresarial (31), historia alternativa (20) y poderes urbanos (16). Las fuentes son listas de rankings como "男生作品榜" (52), "免费榜" (43) y "新书推荐榜" (38).

La innovacion metodologica esta en la construccion de los pares de entrenamiento: el campo `user` se procesa con un modelo para suprimir los patrones narrativos que se quieren ensenar, y la respuesta debe regenerarlos. Ademas se anaden 88 muestras de juicio estructural como entrenamiento cruzado. El autor no especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; solo publica curvas de perdida por epoca.

## Capacidades

- Generacion de texto creativo en chino, orientada a aperturas de novelas web.
- Aplicacion de estructura narrativa de "黄金三章": gancho inicial, presentacion de conflicto y progresion.
- Reproduccion de patrones comerciales de la novela web china: desarrollo progresivo del protagonista, confrontacion con antagonistas y contraste de personajes.
- Escritura en mas de 20 generos, desde fantasia oriental hasta romance empresarial, historia alternativa o terror.
- Generacion de texto continuo de hasta aproximadamente 1500 caracteres antes de degradarse.
- Soporte conversacional basico (pipeline `text-generation`, etiqueta `conversational`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al chino segun la etiqueta de idioma.

## Casos de uso

- Generacion de aperturas de novelas web: el adaptador produce los primeros capitulos de una obra en chino aplicando la estructura de "黄金三章", util para autores que necesitan un borrador inicial con gancho comercial.
- Prototipado rapido de premisas: un editor puede generar varias aperturas para distintos generos (fantasia oriental, romance empresarial, historia alternativa) y comparar cual tiene mejor gancho antes de encargar el desarrollo completo.
- Asistencia a escritores noveles: el modelo sirve como referencia de estructura narrativa, mostrando como se introduce un conflicto y se presenta al protagonista en los primeros parrafos.
- Generacion de variantes de un mismo arranque: dado un esquema de personajes y conflicto, el adaptador puede producir distintas versiones del capitulo inicial para elegir la mas adecuada.
- Creacion de contenido para plataformas de lectura: generacion de borradores de apertura para catalogos de novelas por entregas, con control de genero mediante el prompt.
- Investigacion sobre estilos narrativos: el adaptador permite estudiar que patrones estructurales emergen al condicionar el modelo con inicios de novelas de exito, util para analisis de cultura popular china.
- Fine-tuning posterior: al ser un adaptador PEFT, puede servir como punto de partida para especializaciones adicionales sobre el mismo modelo base sin necesidad de reentrenar los 27B de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye curvas de perdida de entrenamiento (loss por paso y media por epoca) y una comparacion cualitativa entre las tres generaciones del adaptador, sin metricas numericas de evaluacion.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,9 GB en disco; el modelo base Qwen3.8-27B-FP8 requiere espacio adicional para sus pesos en FP8.
- La carga en el ejemplo oficial usa `FineGrainedFP8Config(dequantize=True)` con `dtype="bfloat16"` y `device_map={"": "cuda:0"}`, lo que implica de-cuantizar el base a bfloat16 en memoria: se necesitan aproximadamente 54 GB de VRAM solo para los pesos del modelo de 27B en bfloat16.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para cargar el base de-cuantizado con holgura. En GPUs de consumo (RTX 4090 de 24 GB) no cabe en bfloat16; seria necesario cuantizar el base a 4 bits, algo no documentado en la ficha.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `peft`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la combinacion de FP8 y adaptador PEFT puede requerir verificacion adicional en esos motores.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giaoimgiao/18plus-chinese-novel | LoRA sobre base de 27B | No disponible | Aperturas de novela web china | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 (base) | 27B | No disponible | Modelo generalista multilingue | No disponible en la ficha | Hugging Face |
| LoRA "黄金三章" del mismo autor | LoRA sobre el mismo base | No disponible | Apertura de novela web china (generacion anterior) | No disponible en la ficha | No disponible en la ficha |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Degradacion por repeticion: el autor advierte que por encima de 1500 caracteres generados aparece con probabilidad un fenomeno de "刷字" (repeticion de texto por degeneracion de la atencion). Recomienda limitar cada generacion a 1500 caracteres o continuar por segmentos.
- Cobertura linguistica restringida al chino; no hay evidencia de buen rendimiento en otros idiomas.
- El adaptador esta especializado en un dominio muy concreto (aperturas de novela web china) y no se espera buen rendimiento en tareas generales de razonamiento, codigo o matematicas.
- El nombre del repositorio incluye "18plus", pero la model card no especifica politicas de contenido ni filtros; conviene revisar el contenido generado antes de publicarlo.
- La licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base Qwen3.8-27B-FP8, que no se detalla en la informacion disponible.
- Riesgo de alucinacion y de incoherencia narrativa en generaciones largas, segun los propios historicos del autor (las dos generaciones anteriores presentaban confusion de personajes y discontinuidad argumental).
- El adaptador requiere cargar el modelo base de 27B, lo que implica un coste de infraestructura elevado para un caso de uso de nicho.
- No hay evaluacion independiente ni benchmarks publicados; las afirmaciones de mejora son cualitativas y provienen del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giaoimgiao/18plus-chinese-novel
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
