# ffh92r32rm0/Cajal-1

## Resumen

Cajal-1 es un modelo de codificación cerebral (brain encoding model) desarrollado por el usuario ffh92r32rm0. Su función es predecir, a partir de un vídeo con audio, la respuesta hemodinámica de la corteza cerebral humana tal y como la registraría un escáner de fMRI. Concretamente, genera una predicción cada 1,49 segundos para cada uno de los 20.484 vértices de la superficie cortical fsaverage5, lo que lo convierte en una herramienta de neurociencia in silico.

El modelo se apoya en tres modelos fundacionales preentrenados que actúan como extractores de características: V-JEPA 2 para movimiento y escenas, SigLIP para objetos y significado visual, y Whisper para sonido y habla, con la opción de incorporar Qwen3 para el contenido lingüístico. Estas representaciones se combinan mediante un transformer causal de 12 capas y 218,8 millones de parámetros que modela el retardo hemodinámico y mantiene memoria de los últimos 91 segundos.

Su relevancia actual radica en que supera a TRIBE v2, el modelo de referencia en esta tarea, en un 16 % de correlación media (parcel) sobre los mismos segmentos de test del dataset movie10 de CNeuroMod. Esto permite diseñar y refinar experimentos de neuroimagen antes de reservar tiempo de escáner, además de explorar qué redes corticales se activan ante estímulos naturales sin necesidad de datos cerebrales reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 12 capas con extractores multimodales (V-JEPA 2, SigLIP, Whisper, Qwen3 opcional) |
| Parametros totales | 218.752.604 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 91 segundos de memoria temporal (equivalente a ~61 pasos de 1,49 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el componente de audio Whisper y el opcional Qwen3 aportan cobertura multilingüe, pero no se especifica) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Cajal-1 es un modelo de codificación cerebral, no un modelo generativo de lenguaje. Su arquitectura consta de tres etapas. Primero, tres modelos fundacionales procesan el vídeo y el audio: V-JEPA 2 extrae características de movimiento y escenas, SigLIP de objetos y semántica visual, y Whisper de sonido y habla; opcionalmente Qwen3 aporta la transcripción lingüística. De cada modalidad se toma un resumen cada 1,49 segundos, que es el ritmo de adquisición de un escáner fMRI. Segundo, un transformer causal de 12 capas y 218,8 millones de parámetros fusiona esas representaciones, mantiene memoria de los últimos 91 segundos y aprende el retardo hemodinámico entre el evento visual o sonoro y la respuesta de flujo sanguíneo. Tercero, una cabeza de lectura (readout) proyecta el estado interno sobre los 20.484 vértices de la superficie cortical fsaverage5, pudiendo generar la respuesta del espectador medio o la de uno de los 41 sujetos de entrenamiento.

El entrenamiento se realizó sobre aproximadamente 3.100 grabaciones de fMRI de personas viendo episodios de televisión, películas y clips de vídeo, observando fotografías y escuchando historias. No se especifica el número exacto de tokens ni la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO, algo esperable dado que no es un modelo de lenguaje. La innovación técnica destacable es la integración de extractores multimodales congelados con un transformer temporal que modela explícitamente la dinámica hemodinámica, lo que permite predecir la actividad cortical sin necesidad de escáner en tiempo de inferencia.

## Capacidades

- Predicción de actividad cortical: genera una estimación de la respuesta fMRI para cada uno de los 20.484 vértices de la superficie fsaverage5 a partir de vídeo con audio.
- Codificación multimodal: integra información visual (movimiento, escenas, objetos) y auditiva (sonido, habla) en una única representación temporal.
- Memoria temporal de 91 segundos: captura dependencias contextuales largas propias de estímulos naturales como películas o episodios.
- Modelado del retardo hemodinámico: aprende el desfase entre el evento en pantalla y la respuesta de flujo sanguíneo.
- Predicción personalizada: puede generar la respuesta del espectador medio o la de uno de los 41 sujetos de entrenamiento.
- Generación de mapas de categorías: permite contrastar respuestas predichas ante categorías visuales (caras, lugares, cuerpos, palabras) sin usar datos cerebrales reales.
- Soporte opcional de contenido lingüístico mediante Qwen3 para enriquecer la representación del habla.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje; su pipeline es de codificación estímulo-respuesta.

## Casos de uso

- Diseño de experimentos antes del escáner: introducir un localizador, un nuevo set de estímulos o una película en el modelo para ver qué redes corticales se activan y refinar el diseño antes de reservar tiempo de fMRI, reduciendo costes y sesiones fallidas.
- Selección de estímulos en neurociencia cognitiva: comparar varios clips o paradigmas experimentales según la respuesta cortical predicha para elegir el que mejor active las áreas de interés.
- Estudio de especialización funcional: generar mapas de categorías (caras, lugares, cuerpos) a partir de un localizador sintético y contrastarlos con la literatura, como ya se hizo con el parahippocampal place area y el extrastriate body area.
- Análisis de películas y contenido audiovisual: predecir qué regiones corticales se reclutan al visionar una secuencia concreta, útil para estudios de neurocinemática.
- Docencia y divulgación: usar el cuaderno de demostración en Google Colab para ilustrar cómo responde la corteza ante un vídeo, sin necesidad de datos reales ni de escáner.
- Investigación en modelos computacionales del cerebro: servir como baseline o componente de un pipeline mayor para comparar hipótesis sobre codificación neural y dinámica hemodinámica.
- Evaluación de modelos fundacionales visuales y auditivos: medir qué representaciones (V-JEPA 2, SigLIP, Whisper) predicen mejor la actividad cortical en distintas regiones.

## Benchmarks y rendimiento

Los resultados publicados comparan Cajal-1 con TRIBE v2 sobre los segmentos reservados de movie10 (The Bourne Supremacy, The Wolf of Wall Street, Hidden Figures, fragmentos 06 y 10), con 40 ejecuciones de fMRI del dataset CNeuroMod movie10. La métrica es la correlación de Pearson entre actividad predicha y medida por ejecución, tras un filtro paso alto de 128 segundos.

| Metrica | Cajal-1 | TRIBE v2 | Ratio | Ejecuciones donde Cajal-1 gana |
|---|---|---|---|---|
| Espectadores conocidos, parcel | 0,183 | 0,157 | 1,16× [1,09; 1,25] | 27 / 32 |
| Espectadores conocidos, vertex | 0,119 | 0,097 | 1,24× [1,16; 1,33] | 29 / 32 |
| Espectadores conocidos, parcel, readout de cerebro medio en ambos | 0,176 | 0,157 | 1,12× | No disponible |
| sub-06, parcel | 0,180 | 0,142 | 1,27× [1,07; 1,45] | 7 / 8 |

Los corchetes son intervalos de bootstrap del 95 % sobre las ejecuciones (10.000 remuestreos). Un ensemble de tres semillas de Cajal-1 alcanza 1,19×; la versión publicada es la mejor semilla individual. El código empaquetado reproduce estos números: `tests/test_e1_parity.py` reevalúa las 40 ejecuciones y coincide con la evaluación original con un margen de 0,001 por ejecución (media 0,1822 frente a 0,1822).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 218,8 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,9 GB, y en fp16 alrededor de 0,45 GB, a lo que hay que sumar la memoria de los extractores V-JEPA 2, SigLIP y Whisper, que son los componentes más pesados.
- GPU recomendadas: no se especifican. Por el tamaño del transformer, cualquier GPU consumer con suficiente memoria para los extractores debería ser viable; una RTX 4090 o superior ofrece margen holgado.
- Cabe en GPU consumer: probablemente sí, dado el reducido tamaño del transformer, aunque el consumo real depende de los modelos fundacionales auxiliares.
- Opciones de despliegue: PyTorch 2.1 o superior con Python 3.10 o superior, según los requisitos del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El modelo genera una predicción cada 1,49 segundos de estímulo, pero no se publican tiempos de inferencia por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Rendimiento (parcel, espectadores conocidos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cajal-1 | 218,8 M (transformer) + extractores | 91 s | 0,183 | CC BY-NC 4.0 | Hugging Face |
| TRIBE v2 | No disponible | No disponible | 0,157 | No disponible | Checkpoint publicado |
| Otros modelos de codificación cerebral | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible es con TRIBE v2, que es el referente en la tarea y sobre cuyo conjunto de test se evalúa Cajal-1. No se han identificado en la información proporcionada otras alternativas comparables con especificaciones detalladas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó principalmente con películas y vídeos, por lo que aprende peor estímulos estáticos aislados. En los mapas de categorías recupera bien lugares y cuerpos, solo parcialmente caras (encuentra el surco temporal superior pero débilmente el área fusiforme de caras) y falla con palabras escritas y objetos sobre fondo blanco.
- Riesgo de alucinación: en sentido estricto, no genera texto, pero sus predicciones corticales pueden no corresponder a la actividad real en estímulos fuera de la distribución de entrenamiento; los mapas de categorías son una demostración exploratoria y no una comparación formal con mapas de localizador medidos.
- Limitaciones de contexto o idioma: la memoria temporal está acotada a 91 segundos; no se especifican los idiomas cubiertos por los componentes de audio y lenguaje.
- Restricciones de licencia: CC BY-NC 4.0 prohíbe el uso comercial. Cualquier aplicación en producto o servicio requiere autorización expresa del autor.
- Caveats para producción: el modelo depende de varios modelos fundacionales externos, lo que incrementa la complejidad del despliegue y los requisitos de memoria; la licencia no comercial limita su integración en pipelines comerciales; la reproducibilidad está avalada por el test de paridad incluido, pero los resultados se limitan al conjunto movie10 y a los sujetos de entrenamiento.
- Los resultados de los benchmarks son correlaciones moderadas (0,18 en parcel), no predicciones perfectas; deben interpretarse como una mejora relativa frente a TRIBE v2, no como una reconstrucción fiable de la actividad cerebral individual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ffh92r32rm0/Cajal-1
- Cuaderno de demostración: https://huggingface.co/ffh92r32rm0/Cajal-1/blob/main/demo.ipynb
- Requisitos: https://huggingface.co/ffh92r32rm0/Cajal-1/blob/main/requirements.txt
- Test de paridad: https://huggingface.co/ffh92r32rm0/Cajal-1/blob/main/tests/test_e1_parity.py
- Dataset CNeuroMod movie10: no disponible en la información proporcionada
- Paper de TRIBE v2: no disponible en la información proporcionada
