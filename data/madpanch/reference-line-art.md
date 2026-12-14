# madpanch/reference-line-art

## Resumen

Reference-line-art es un adaptador LoRA de rango 16 sobre el modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por el usuario madpanch (equipo liderado por @Panchangam18) para la competicion White Circle Halo. El adaptador ensena al modelo base a dibujar un objeto fotografiado como una unica linea continua de boligrafo, escribiendo un programa de dibujo (pen program) que se renderiza como trazo de tinta sobre la imagen de referencia.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso muy especifico de ajuste fino con aprendizaje por refuerzo (online GRPO) sobre un modelo vision-lenguaje, con una recompensa compuesta por una metrica geometrica determinista de alineacion de contornos (peso 0,7) y una puntuacion de un juez externo (peso 0,3). Por otro, es un ejemplo honesto de resultados limitados: el checkpoint seleccionado (update 30) mejora a la base en la evaluacion interna, pero con solo 12 episodios pareados y un margen que el propio autor califica de optimista.

El adaptador tiene 7.716.864 parametros entrenables, se distribuye bajo licencia Apache 2.0 y requiere el modelo base Inkling-2-Mini en la revision fcd43a4241eb71e9f56f5f4d4bb125438cc613d9. No es un modelo autonomo: sin el base no funciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Inkling-2-Mini (image-text-to-text) |
| Parametros totales | No disponible para el adaptador; 7.716.864 parametros entrenables en la LoRA |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa --max-model-len 8192) |
| Tipos de cuantizacion | No disponible (el ejemplo de servicio usa --quantization inkling2 en vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); exportable a formato de motor vLLM mediante script de Halo |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 16 y alpha 32, con dropout 0, aplicada exclusivamente a la autoatencion del modelo de lenguaje: q_proj, k_proj, v_proj, o_proj y relative_position_bias. El modelo base es Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text de Thinking Machines, cargado mediante la clase Inkling2LoopForConditionalGeneration. El entrenamiento parte del base sin SFT previo ni adaptador anterior.

El metodo es GRPO online de dos turnos con un recolector de imagenes propio (photo_ink/native.py), construido sobre DistributedTrainerMixin de Halo y GRPOTrainer de TRL. En cada actualizacion se muestrean 4 intentos (borrador mas inspeccion y revision) sobre una fotografia de entrenamiento con la politica actual; se normalizan z-score las 4 recompensas terminales y se da un paso de optimizador con ratio de importancia a nivel de secuencia, epsilon 0,005 y sin KL contra referencia. La recompensa combina 0,7 x puntuacion geometrica determinista de alineacion de contornos (con penalizacion por acumulacion de tinta en zonas claras y lisas) y 0,3 x puntuacion de un juez claude-sonnet-5-5 (media de parecido, detalle y factura). Los episodios invalidos o truncados puntuan 0; una revision fallida recae en el borrador con penalizacion de 0,15. Los datos son 10 fotografias de entrenamiento de Met Open Access (CC0) con mascaras de primer plano DeepLabV3, en orden fijo. Hiperparametros: lr 3e-5 constante, AdamW en BF16, max grad norm 1.0, temperatura 1.0, hasta 6.144 tokens de finalizacion por turno, semilla 12121980. Se planificaron 50 actualizaciones; la ventana de 78.000 s termino tras la actualizacion 40. El adaptador publicado es el checkpoint 30, elegido tras evaluar los checkpoints 10, 20, 30 y 40. Computo: una Modal B200, unas 21 h, con aproximadamente 2.000 s por actualizacion, mayoritariamente muestreo.

## Capacidades

- Generacion de programas de dibujo de linea continua a partir de una fotografia, en un esquema de dos turnos (borrador y luego inspeccion/revision con respuesta KEEP_DRAWING o programa de reemplazo).
- Razonamiento visual sobre la imagen: el segundo turno superpone la ruta del trazo sobre la foto junto a la tinta renderizada para decidir si revisa.
- Generacion de codigo en un dominio acotado: el modelo escribe un programa de boligrafo que se ejecuta para producir el trazo.
- Capacidad multimodal heredada del base Inkling-2-Mini (image-text-to-text), aunque el adaptador solo se ha entrenado para la tarea de dibujo.
- Soporte de tool calling, agentes multi-paso o thinking mode: no documentado en la informacion disponible para este adaptador.
- Capacidades multilingues: no documentadas; el adaptador no aporta datos al respecto.

## Casos de uso

- Generacion artistica de retratos de linea: dada una fotografia de un objeto o persona, el modelo produce un programa que se renderiza como dibujo de una sola linea, util para ilustracion editorial o merchandising.
- Prototipado de estilos de tinta en estudios de diseno: el esquema de dos turnos permite iterar el trazo con una revision informada por la superposicion sobre la foto, reduciendo el numero de bocetos manuales.
- Investigacion en RL para modelos multimodales: el adaptador y su receta (GRPO online, recompensa geometrica mas juez) sirven como referencia reproducible para experimentos de ajuste fino con recompensas compuestas.
- Evaluacion de pipelines de dibujo programatico: el modelo emite programas de boligrafo ejecutables, lo que permite medir calidad geometrica de forma determinista sin intervencion humana.
- Filtrado y curaduria de datasets de line art: el modelo puede generar candidatos de trazo para ampliar un corpus de dibujo a partir de fotografias etiquetadas.
- Demo educativa de PEFT y vLLM: el adaptador documenta el flujo completo de carga con PEFT, exportacion con el script de Halo y servicio con vLLM usando --enable-lora y --max-lora-rank 32, util como plantilla para desplegar adaptadores multimodales.

## Benchmarks y rendimiento

Evaluacion sin juez externo (solo metrica geometrica determinista), 4 fotos reservadas de Met x 3 semillas, 12 episodios por checkpoint:

| Checkpoint | Media (12 episodios) | Semilla 12121980 | Semilla 12122080 | Semilla 12122180 | Validos | Parejas ganadas/perdidas vs base |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Base Mini | 0,3719 | 0,4198 | 0,3752 | 0,3206 | 11/12 | - |
| Update 10 | 0,3708 | 0,3501 | 0,3195 | 0,4426 | 11/12 | 5 / 7 |
| Update 20 | 0,3151 | 0,2820 | 0,3442 | 0,3191 | 9/12 | 3 / 8 |
| Update 30 (este adaptador) | 0,4245 | 0,4208 | 0,4321 | 0,4205 | 12/12 | 8 / 4 |
| Update 40 (checkpoint-40/) | 0,3413 | 0,2923 | 0,3317 | 0,3998 | 11/12 | 2 / 10 |

El propio autor advierte que el checkpoint 30 se eligio tras ver estas puntuaciones sobre las mismas cuatro fotos, por lo que su ventaja sobre la base (0,053, error estandar pareado 0,0415) es optimista. Los otros tres checkpoints puntuaron igual o por debajo de la base y la curva no es monotona. Doce episodios pareados son insuficientes para establecer una mejora general. Un piloto anterior de GRPO offline (checkpoint no publicado) obtuvo 0,2955 frente a 0,3794 de la base en las mismas fotos y semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Inkling-2-Mini, no del adaptador (7,7 M de parametros entrenables).
- GPU recomendadas: el entrenamiento se realizo en una Modal B200; el ejemplo de servicio con vLLM usa la imagen Blackwell 1.3.1, lo que sugiere GPUs de esa generacion.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: PEFT con Transformers (clase Inkling2LoopForConditionalGeneration mas PeftModel) o vLLM tras exportar el adaptador con scripts/after_training/export_engine_adapter.py y servir con --enable-lora --max-lora-rank 32 --lora-target-modules qkvr wo_ud --max-model-len 8192.
- Latencia y throughput: no disponibles. El autor advierte que no deben compararse resultados entre motores de inferencia, porque Transformers y vLLM muestrean de forma distinta.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros adaptadores o modelos comparables de dibujo de linea continua. La unica comparacion documentada es contra el modelo base Inkling-2-Mini (ver tabla de benchmarks) y contra un piloto de GRPO offline no publicado.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo base Inkling-2-Mini en la revision fcd43a4241eb71e9f56f5f4d4bb125438cc613d9 y no funciona sin el.
- Entrenado con solo 10 fotografias de entrenamiento, en orden fijo; el riesgo de sobreajuste a ese conjunto es alto y la generalizacion a otras fotos no esta demostrada.
- La mejora sobre la base es marginal y estadisticamente fragil (12 episodios pareados, error estandar pareado 0,0415); no debe asumirse una mejora general.
- El checkpoint 30 se selecciono tras evaluar sobre las mismas fotos reservadas usadas para reportar, lo que introduce sesgo de seleccion reconocido por el autor.
- Los programas de boligrafo generados deben tratarse como codigo no confiable y ejecutarse solo en un entorno aislado; la model card no detalla el resto de esa advertencia.
- Idiomas soportados no documentados; la tarea es fundamentalmente visual y no linguistica.
- No se documentan sesgos conocidos, tasas de alucinacion ni restricciones adicionales de licencia comercial mas alla de Apache 2.0.
- La comparacion entre motores de inferencia no es valida segun el autor; fijar el motor antes de medir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madpanch/reference-line-art
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/madpanch/reference-line-art
- Writeup (Space): https://huggingface.co/spaces/madpanch/reference-line-art
- Repositorio Halo: https://github.com/whitecircle/halo
- Codigo de evaluacion (rama submission): https://github.com/Panchangam18/halo/tree/submission
