# Mateenkhan1122/alif-arabic-07-100m

## Resumen

MSSE-100M-Arabic-7 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen (publicado en el Hub bajo el usuario Mateenkhan1122). Se trata de un modelo base preentrenado de tipo causal language model con arquitectura Mixture-of-Experts dispersa, de aproximadamente 98,6 millones de parametros totales y unos 61 millones activos por token. No ha recibido ajuste por instrucciones ni alineamiento de seguridad.

El modelo combina atencion grouped-query con atencion local de ventana deslizante de 4096 tokens y capas globales intercaladas (capas 3, 7 y 11), junto con expertos compartidos y enrutados con top-2 por token. Se entreno con un objetivo de 625 millones de tokens sobre texto en arabe procedente del dataset MSSE-Dataset-Arabic, con secuencias de 2048 tokens. Su relevancia actual es limitada pero clara como pieza de investigacion: es un ejemplo reproducible y pequeno de MoE dispersa aplicada a una lengua de bajos recursos, util para experimentar con enrutamiento de expertos, atencion multi-escala y fine-tuning posterior sin requerir infraestructura de gran escala.

El repo ocupa 0,2 GB, los pesos se distribuyen en FP16 safetensors y el modelo requiere codigo propio (no es compatible con `AutoModelForCausalLM`). A fecha de la ficha registra 0 descargas y 0 likes, por lo que no existe validacion comunitaria independiente del rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con Mixture-of-Experts dispersa (top-2 de 6 expertos enrutados + 1 experto compartido por capa), atencion grouped-query y atencion local/global multi-escala |
| Parametros totales | 98.550.272 (98,6 M) |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | Entrenado con 2048 tokens; maximo configurado 8192 (no entrenado por encima de 2048); ventana local de 4096 tokens en capas locales |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas y un tamano oculto de 512. La atencion usa 8 cabezas de consulta y 2 cabezas de clave-valor (grouped-query attention). La atencion es multi-escala: las capas locales emplean una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (indice desde 0) usan atencion global. Cada capa incluye un experto compartido que se ejecuta siempre y 6 expertos enrutados de los que se activan los 2 mejores por token; el bloque de experto es SwiGLU con tamano intermedio 512. El enrutador se regulariza con una perdida auxiliar de balanceo de carga de coeficiente 0,01. Otras decisiones: RMSNorm en pre-norm, embeddings posicionales rotatorios con theta 500.000, pesos de entrada y salida atados y capas lineales sin sesgo.

El reparto de parametros es el siguiente: expertos (todas las capas) 66.060.288; embedding de tokens (atado) 24.576.000; atencion 7.864.320; enrutadores 36.864; normalizacion 12.800; total 98.550.272. El vocabulario es de 48.000 tokens y usa el MSSE-Tokenizer.

El entrenamiento empleo AdamW con betas (0,9, 0,95), tasa de aprendizaje maxima 6e-4, calentamiento de 200 pasos y decaimiento coseno hasta el 10 % del pico, weight decay 0,1, recorte de gradiente 1,0 y precision mixta (bfloat16 o float16). Se procesaron 131.072 tokens por paso de optimizador durante aproximadamente 4.769 pasos planificados, con objetivo de 625 millones de tokens. La semilla de inicializacion es 1234, compartida en toda la familia. En el preprocesado, cada registro se convierte a texto uniendo campos como instruccion y respuesta con saltos de linea, se tokeniza cada documento, se termina con `</s>` y se empaqueta en secuencias de longitud fija. No se documenta RLHF, DPO ni ninguna fase de ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en arabe (continuacion de prompt, texto libre).
- Modelo base preentrenado: no esta ajustado para seguir instrucciones ni para mantener formato de chat.
- Razonamiento y matematicas: no se documentan capacidades especificas ni resultados que las respalden.
- Codigo: no se documenta soporte especifico.
- Tool calling / function calling: no soportado de forma nativa (al no haber ajuste por instrucciones).
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al arabe; se espera rendimiento debil fuera de ese idioma segun la propia model card.
- Capacidad especial: enrutamiento disperso de expertos con experto compartido; decodificacion por muestreo con temperatura (el ejemplo de la model card usa temperatura 0,8) y parade en `</s>`.
- Longitud de generacion practica: el ejemplo oficial recorta la entrada a los ultimos 2048 tokens.

## Casos de uso

- Investigacion sobre MoE pequenas: permite reproducir y modificar el enrutamiento top-2, la perdida auxiliar de balanceo y la combinacion de atencion local y global con un coste de computo (menos de 100 M de parametros) accesible en CPU o en una sola GPU de consumo.
- Punto de partida para fine-tuning en arabe: al ser un modelo base con licencia CC-BY-4.0, se puede ajustar con datasets propios (cabe en una GPU con 8-16 GB en FP16/BF16) para tareas acotadas como completado de texto o clasificacion con cabeza nueva.
- Generacion de continuaciones de texto en arabe para ejercicios academicos: el script de la model card permite generar hasta 100 tokens con muestreo y temperatura, util para demostrar el funcionamiento de un LM causal sin dependencias de frameworks de alto nivel.
- Experimentos de eficiencia de inferencia: comparar latencia y activaciones de un MoE disperso (61 M activos frente a 98,6 M totales) con un modelo denso de tamano similar, midiendo el coste real del enrutamiento.
- Docencia sobre tokenizacion y preprocesado: el pipeline documentado (union de campos con saltos de linea, `</s>` por documento, empaquetado de secuencias) sirve como ejemplo de preparacion de datos para lenguas de bajos recursos.
- Ablaciones de atencion multi-escala: sustituir capas globales por locales (o viceversa) y medir el impacto en la perdida dentro del rango de 2048 tokens, dado que el entrenamiento nunca excedio esa longitud.
- Generacion de datos sinteticos en arabe para preentrenamiento ligero: con supervision humana y filtrado, las salidas pueden usarse como corpus de arranque, siempre que se revise el contenido y se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es una perdida aproximada de 2 a 3 durante el entrenamiento, cifra que el autor califica como aproximada y que no permite inferir calidad de uso.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 0,2 GB para los pesos (98,6 M de parametros), mas overhead de activaciones y cache KV; debe caber holgadamente en cualquier GPU con 2-4 GB.
- GPU recomendadas: no requiere hardware de centro de datos; funciona en GPU de consumo como una RTX 3060/4060 o una RTX 4090 sin problemas. A100/H100 no aportan ventaja practica dado el tamano.
- Ejecucion en CPU: viable, con latencia de milisegundos por token por el reducido numero de expertos activos.
- Opciones de despliegue: no es compatible con `AutoModelForCausalLM`; la carga documentada es manual con `safetensors`, `tokenizers` y el `model.py` propio del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

No disponible: no se dispone de datos de rendimiento de este modelo para situar una comparativa cuantitativa frente a alternativas.

| Aspecto | MSSE-100M-Arabic-7 | MSSE-100M-Urdu-1..8 (misma familia) |
|---|---|---|
| Parametros totales | 98,6 M | No disponible en la informacion recibida |
| Parametros activos | ~61 M | No disponible |
| Contexto de entrenamiento | 2048 tokens | 625 M tokens objetivo (mencionado como mismo entrenamiento) |
| Idioma | Arabe | Urdu |
| Licencia | CC-BY-4.0 | No disponible |
| Disponibilidad | Repo publico con 0 descargas | Repos publicos de la misma familia |

No se detallan alternativas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente; no esta alineado ni ajustado por instrucciones.
- Sesgos: puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento. No se documenta ninguna evaluacion de sesgo.
- Alucinacion: riesgo alto por tamano y datos limitados; no hay filtrado de salidas ni medidas de seguridad.
- Idioma: entrenado para una unica categoria (arabe); se espera rendimiento debil fuera del arabe.
- Contexto: entrenado solo hasta 2048 tokens aunque la configuracion admita 8192; usar la ventana ampliada degradara la calidad al no haber sido expuesta en el entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribucion y sin restricciones adicionales; las peticiones de "uso responsable" de la model card son solicitudes y no condiciones de licencia.
- Integracion: no funciona con `AutoModelForCausalLM`; requiere cargar el `model.py` del repositorio, lo que complica pipelines estandar y aumenta la superficie de mantenimiento.
- Produccion: no apto para decisiones medicas, legales, financieras o de seguridad, ni para cualquier escenario donde un error pueda causar dano.
- Metrica de calidad ausente: la perdida de 2 a 3 no es indicativa de utilidad; antes de desplegar en cualquier tarea real hay que evaluar con datos propios.
- Adopcion nula: 0 descargas y 0 likes implican ausencia de pruebas por terceros del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-07-100m
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Familia de modelos MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia de modelos MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia de modelos MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia de modelos MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia de modelos MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia de modelos MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia de modelos MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Familia de modelos MSSE-100M-Urdu-8: no disponible (la model card corta el listado en el numero 8)
- Paper: no disponible
- Blog o demo: no disponible
