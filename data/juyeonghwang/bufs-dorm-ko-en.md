# JuyeongHwang/bufs-dorm-ko-en

## Resumen

bufs-dorm-ko-en es un modelo de traduccion automatica coreano-ingles especializado en el dominio de la administracion de residencias universitarias. Lo desarrolla Juyeong Hwang, estudiante de la especialidad de chino, como proyecto de la asignatura "Creacion de traductores automaticos con IA personalizada" (profesor Ryu Beop-mo) del segundo semestre de 2026 en la Universidad de Estudios Extranjeros de Busan (BUFS). El modelo parte de Helsinki-NLP/opus-mt-ko-en y se afina con frases reales de atencion al estudiante internacional del segundo dormitorio Oeseong, un edificio femenino fuera del campus.

La relevancia del modelo es acotada pero clara: los traductores genericos confunden terminos administrativos coreanos especificos del entorno de residencias (por ejemplo, traducen "퇴사" como "retirement" en lugar de "eviction" o "check-out"), y este ajuste corrige ese tipo de errores. Se trata de un MarianMT de 77.484.009 parametros con contexto de 128 tokens de entrada, orientado exclusivamente a frases cortas de tramites, avisos y consultas de estudiantes.

No es un modelo de proposito general: es una adaptacion de dominio pequena, con licencia Apache 2.0, pensada para borradores de traduccion que un responsable humano revisa antes de enviarlos. Su interes tecnico esta en la metodologia de entrenamiento en dos fases y en la documentacion honesta de sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.484.009 (77,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens de entrada y 128 tokens de salida (max_input_length=128, max_new_tokens=128) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | coreano (ko) como origen, ingles (en) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers (AutoModelForSeq2SeqLM, AutoTokenizer) |
| Modelo base | Helsinki-NLP/opus-mt-ko-en |
| Pipeline | translation |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer encoder-decoder MarianMT con 77,9 millones de parametros, disenado originalmente por el grupo Language Technology de la Universidad de Helsinki para traduccion neuronal. No hay innovaciones arquitectonicas propias; el trabajo se concentra en la adaptacion de dominio mediante ajuste fino completo de todos los pesos.

El entrenamiento se organizo en dos fases. La primera uso un corpus integrado de 2.065 pares (925 pares propios recogidos de la experiencia laboral en la administracion del dormitorio, mas 1.400 pares de otros dominios: 900 avisos universitarios y 500 respuestas de oficina de inmigracion), durante 12 epocas. La segunda fase uso 665 pares propios durante 6 epocas. El ajuste se hizo con learning rate 2e-5, batch efectivo de 16, semilla 42 y early stopping con paciencia 3. Los datos propios se dividieron en 666 de entrenamiento, 132 de validacion y 127 de test, con control de fugas por similitud (umbral 0,85) y verificacion de cero pares solapados entre conjuntos. Se excluyeron en la recoleccion las frases con datos personales (nombres, numeros de estudiante, telefonos, numeros de habitacion).

La comparacion interna del autor muestra que el ajuste completo supera claramente a LoRA en este tamano de modelo: con los mismos 666 pares y 12 epocas, el ajuste completo alcanza BLEU 29,51 frente a 20,96 de LoRA r=8 sobre q_proj y v_proj (294.912 parametros entrenables, 0,38 % del total). Tambien documenta que el entrenamiento en dos fases supera tanto al entrenamiento solo con datos propios (BLEU 29,51) como a la mezcla simple de todos los datos en una sola fase (BLEU 28,63).

## Capacidades

- Traduccion de coreano a ingles de frases administrativas de residencia universitaria: avisos, consultas de estudiantes y respuestas de la oficina.
- Cobertura de 11 categorias tematicas: instalaciones, entrada y salida, vida en el dormitorio, normas y avisos, pagos, seguridad y prevencion, atencion general, documentacion, correo y paqueteria, tarjetas y control de acceso, y perdidas y robos.
- Tres tipos de texto: avisos (538 ejemplos), consultas (223) y respuestas (164).
- Vocabulario de dominio de 101 terminos, usado para unificar la notacion de las traducciones de referencia durante la construccion del corpus.
- Generacion con busqueda por haces (num_beams=4) y decodificacion determinista (do_sample=False), la configuracion con la que se midieron los resultados.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo "thinking".
- No tiene capacidades multimodales (sin vision ni audio).
- No es un modelo conversacional: no mantiene contexto entre turnos, cada frase se traduce de forma independiente.

## Casos de uso

- Borradores de avisos para estudiantes internacionales: la oficina redacta el aviso en coreano, el modelo produce un borrador en ingles y un responsable revisa fechas, horas y terminos antes de publicarlo. Adecuado porque el corpus de entrenamiento proviene de avisos reales del mismo edificio.
- Respuesta a consultas de estudiantes por correo o mensajeria: traduccion de preguntas como la disponibilidad de un paquete en la oficina o la presencia de insectos en la habitacion, con vocabulario especifico ya cubierto.
- Traduccion de normas y reglamentos del dormitorio: el modelo maneja el lexico de sanciones y sistema de puntos, donde el modelo base falla gravemente (traduce "퇴사" como "retirement").
- Preparacion de documentacion bilinguee para tramites de entrada y salida: frases sobre check-in, check-out y plazos de solicitud, siempre con verificacion manual de fechas y horas.
- Formacion de personal de oficina: usar el modelo como apoyo para que el personal sin dominio del ingles componga respuestas y luego las valide un revisor.
- Prototipado de asistentes de traduccion en la web del dormitorio: el modelo es lo bastante pequeno (0,3 GB) para desplegarse en CPU o en una GPU modesta y servir como primera capa de traduccion en un formulario.
- Investigacion sobre adaptacion de dominio en traduccion de bajo recurso: el repositorio documenta con detalle la comparacion entre ajuste completo y LoRA y entre entrenamiento en una y dos fases, lo que lo hace util como referencia metodologica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Test de 127 frases, sacrebleu 2.6.0 con `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp`, generacion con num_beams=4, do_sample=False, max_new_tokens=128.

| Modelo | BLEU | chrF |
|---|---|---|
| Baseline (Helsinki-NLP/opus-mt-ko-en sin ajustar) | 12,55 | 34,03 |
| bufs-dorm-ko-en | 30,57 | 54,05 |
| Diferencia | +18,02 | +20,02 |

Correccion de terminos de dominio en el conjunto de evaluacion (numero de traducciones erroneas):

| Termino | Apariciones | Errores del baseline | Errores del modelo |
|---|---|---|---|
| 퇴사 (salida/desalojo) | 21 | 13 | 0 |
| 입사 (entrada) | 13 | 8 | 2 |
| 생활관/기숙사 (residencia) | 36 | 8 | 0 |
| 사생 (residente) | 7 | 5 | 0 |

Comparacion interna de estrategias de entrenamiento (mismos datos y epocas):

| Configuracion | BLEU | chrF |
|---|---|---|
| Solo datos propios (666 pares, 12 epocas) | 29,51 | 52,18 |
| Mezcla simple (2.065 pares, 12 epocas) | 28,63 | 52,40 |
| Dos fases (2.065 → 665) | 30,57 | 54,05 |

| Metodo | Parametros entrenados | Tamano guardado | Memoria maxima | BLEU | chrF |
|---|---|---|---|---|---|
| Ajuste completo | 77.943.296 | 310 MB | 2,35 GB | 29,51 | 52,18 |
| LoRA r=8 (q_proj, v_proj) | 294.912 (0,38 %) | 1,2 MB | 1,41 GB | 20,96 | 43,37 |

## Requisitos de hardware

- VRAM para inferencia: el modelo pesa unos 310 MB en safetensors; con el runtime de PyTorch y los estados intermedios, la inferencia cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100 o H100. El modelo no aprovecha la capacidad de GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU para cargas moderadas.
- Opciones de despliegue: transformers con AutoModelForSeq2SeqLM (metodo documentado por el autor), exportacion a ONNX Runtime, y servidores de inferencia compatibles con modelos seq2seq de Hugging Face. No se documentan pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma nativa sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (77,9 M de parametros) y la generacion con 4 haces, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras medidas publicadas.
- Memoria de entrenamiento documentada: 2,35 GB maximos con ajuste completo, 1,41 GB con LoRA r=8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bufs-dorm-ko-en | 77,9 M | 128 tokens | 30,57 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ko-en (baseline) | 77,9 M | 128 tokens | 12,55 | Apache 2.0 | Hugging Face |
| LoRA r=8 sobre el baseline | 77,9 M (0,38 % entrenables) | 128 tokens | 20,96 | Apache 2.0 | no publicado como modelo independiente |

La comparacion con otros traductores coreano-ingles de proposito general (por ejemplo, modelos NLLB o traductores comerciales) no esta disponible en la informacion proporcionada; el autor solo compara contra el modelo base y contra su propia variante LoRA.

## Limitaciones y advertencias

- No es apto para uso sin revision humana. El propio autor lo indica: los resultados deben tratarse como borradores.
- Las metricas automaticas no detectan errores graves de contenido: una frase que desplaza la hora limite de las 17:00 a las 19:00 obtuvo chrF 74,3, muy por encima de la media de 54,05.
- Conversion deficiente de formato horario de 24 horas: expresiones como "17시" se convierten mal en algunos casos.
- Dias de la semana: solo 5 de los 6 casos del test se traducen correctamente.
- Categorias con pocos ejemplos (perdidas y robos con 1 frase de test, tarjetas y control de acceso con 2) tienen metricas inestables.
- El test consta de 127 frases con una sola referencia; diferencias de 1-2 puntos en BLEU o chrF pueden ser ruido estadistico.
- El conjunto de test esta publicado: las puntuaciones se midieron antes de su publicacion, y cualquier evaluacion posterior debe comprobar que esas frases no se usaron en entrenamiento.
- Fuera del dominio de administracion de residencias, el modelo no supera al baseline.
- No se garantiza el comportamiento con entradas que contengan datos personales (nombres, telefonos, numeros de estudiante): esas frases se excluyeron del entrenamiento y se recomienda no introducirlas.
- El repositorio no incluye posprocesamiento. El autor verifico que un posprocesamiento de terminologia basado en el glosario empeora ligeramente la metrica (chrF 54,05 → 53,71) porque el 34 % de las referencias (304/905) no siguen la notacion del glosario; solo la conversion horaria aporta una mejora marginal (54,05 → 54,11). La demo aplica unicamente esa conversion, por lo que sus salidas pueden diferir de las puntuaciones publicadas.
- Sesgos conocidos: no se documentan analisis de sesgo de genero, formalidad o variedad dialectal del coreano.
- Riesgo de alucinacion: bajo en el sentido de inventar contenido libre, pero alto en la reproduccion incorrecta de cifras, fechas y horas, que es el error critico en este dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuyeongHwang/bufs-dorm-ko-en
- Demo (Space): https://huggingface.co/spaces/JuyeongHwang/dorm-translator
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
