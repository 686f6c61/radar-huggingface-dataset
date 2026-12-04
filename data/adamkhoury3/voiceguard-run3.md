# AdamKhoury3/voiceguard-run3

## Resumen

VoiceGuard Run 3 es un modelo de deteccion de voz sintetica (anti-spoofing) desarrollado por AdamKhoury3. Su funcion es clasificar un fragmento de audio como voz real o como voz generada por IA, cubriendo tanto sintesis de texto a voz como clonacion de voz. Se trata de un fine-tuning completo de la arquitectura SSL-AASIST, que combina el modelo auto-supervisado XLS-R de 300 millones de parametros de Meta con el clasificador AASIST.

El modelo se entrena sobre los corpus ASVspoof 2019 LA y ASVspoof 5, con un total de aproximadamente 207.000 clips, y se selecciona entre cuatro ejecuciones mediante un conjunto de referencia fijado de antemano (ASVspoof 2021 DF). Los resultados publicados muestran un EER del 5,98% en ese conjunto de referencia, pero degradan notablemente en condiciones mas realistas: 14,51% en In-the-Wild y 37,15% en ML-ITW (redes sociales, 14 idiomas).

Es relevante como ejemplo de sistema de deteccion de deepfakes de audio de codigo y pesos abiertos, aunque el propio autor advierte que es una senal de riesgo y no una prueba concluyente. El repositorio ocupa 1,3 GB y los pesos se distribuyen bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSL-AASIST (XLS-R 300M + AASIST) |
| Parametros totales | no disponible (XLS-R aporta 300M; total del conjunto no indicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio fija de unas 4 s (64.600 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el autor indica mejor rendimiento en ingles claro) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (carga via `voiceguard.ssl_aasist.load_checkpoint`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SSL-AASIST propuesta por Tak et al. (Odyssey 2022): un extractor de caracteristicas auto-supervisado XLS-R de Meta (300M parametros) conectado a un clasificador AASIST. La entrada es audio mono a 16 kHz de aproximadamente 4 segundos (64.600 muestras) y la salida son dos logits, donde el indice 0 corresponde a falso (spoof) y el indice 1 a real (bona fide). El fine-tuning es de extremo a extremo con una tasa de aprendizaje de 1e-6, funcion de perdida ponderada y parada temprana sobre el EER de validacion (mejor epoca: 12).

Los datos de entrenamiento combinan ASVspoof 2019 LA train (25.380 clips) y ASVspoof 5 train (182.357 clips). Se aplican aumentaciones de datos: ruido, canal telefonico, compresion MP3, eco, RawBoost y ventanas aleatorias de 4 segundos. La seleccion del modelo final entre cuatro ejecuciones se realizo sobre el conjunto de referencia ASVspoof 2021 DF con una regla fijada antes de ver los resultados.

## Capacidades

- Clasificacion binaria de audio como voz real o voz sintetica (spoof/bona fide).
- Deteccion de texto a voz y de clonacion de voz.
- Entrada de audio de 16 kHz mono, ventana de aproximadamente 4 segundos.
- Salida de dos logits interpretables como puntuacion de falsedad y de autenticidad.
- Robustez parcial frente a ruido, canal telefonico, compresion MP3 y eco gracias a las aumentaciones de entrenamiento.
- No dispone de generacion de texto, razonamiento, codigo ni vision.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada: el autor indica mejor rendimiento en ingles claro y degradacion en otros idiomas.

## Casos de uso

- Verificacion de autenticidad en llamadas de atencion al cliente: el modelo puede puntuar cada segmento de 4 segundos de una llamada entrante para marcar posibles voces clonadas antes de autorizar operaciones sensibles, usando la salida de logits como senal de riesgo.
- Filtrado previo en plataformas de contenido: procesar audios subidos por usuarios y marcar automaticamente los que superen un umbral de spoof para revision humana, aprovechando la ventana corta de 4 segundos para analizar clips largos por tramos.
- Verificacion de identidad en banca telefonica: combinar la puntuacion del modelo con otros factores (conocimiento, biometria del hablante) para elevar el nivel de autenticacion cuando se detecte voz sintetica.
- Analisis forense de evidencia de audio: usar el modelo como herramienta de triaje que priorice los archivos sospechosos en un flujo de peritaje, siempre con validacion humana posterior.
- Monitorizacion de medios y redes sociales: detectar campanas de desinformacion con audio generado, teniendo en cuenta que el rendimiento cae en ML-ITW (EER 37,15%) y requiere umbrales conservadores.
- Investigacion en anti-spoofing: servir como linea base reproducible y con pesos abiertos para comparar nuevas tecnicas de deteccion sobre ASVspoof 2021 DF e In-the-Wild.
- Control de calidad en pipelines de sintesis de voz: evaluar si un TTS propio produce salidas demasiado facilmente detectables y ajustar el generador.

## Benchmarks y rendimiento

Resultados publicados por el autor, con cada conjunto de test usado una sola vez:

| Conjunto de test | EER | HTER (umbral fijado en dev) |
|---|---|---|
| ASVspoof 2021 DF (muestra de referencia) | 5,98% | 7,55% |
| In-the-Wild (deepfakes reales de internet) | 14,51% | 20,87% |
| ML-ITW (redes sociales, 14 idiomas) | 37,15% | 44,95% |

El propio autor senala que el modelo SSL-AASIST DF publicado originalmente es mas preciso, con un EER del 8,23% en In-the-Wild frente al 14,51% de esta ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone XLS-R de 300M parametros, la inferencia en FP32 requiere del orden de 1,2-1,5 GB de VRAM, y en FP16 aproximadamente la mitad (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, dado el tamano del backbone.
- Opciones de despliegue: el autor proporciona el paquete `voiceguard.ssl_aasist.load_checkpoint` en su repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | EER In-the-Wild | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoiceGuard Run 3 | SSL-AASIST (XLS-R 300M + AASIST) | no disponible (backbone 300M) | 4 s, 16 kHz mono | 14,51% | CC BY 4.0 | Pesos en Hugging Face |
| SSL-AASIST DF publicado (Tak et al.) | SSL-AASIST | no disponible | audio 16 kHz | 8,23% | MIT (codigo y pesos segun credito del autor) | Publicado por los autores originales |
| AASIST (Jung et al.) | AASIST | no disponible | audio 16 kHz | no disponible en la informacion | MIT (segun credito del autor) | Repositorio de los autores |

## Limitaciones y advertencias

- Rendimiento degradado en condiciones reales: EER del 14,51% en In-the-Wild y del 37,15% en ML-ITW, muy lejos del 5,98% del conjunto de referencia.
- Funciona mejor con voz clara en ingles; falla a menudo con fakes de redes sociales, de los generadores de voz mas recientes y en otros idiomas.
- El autor lo describe explicitamente como una senal de riesgo, no como una prueba: no debe usarse como unica base para decisiones importantes.
- Riesgo de falsos positivos y falsos negativos en produccion; requiere umbral calibrado y revision humana.
- Sesgos conocidos: no documentados de forma especifica; la dependencia del idioma y del canal de grabacion puede introducir sesgos de dominio.
- Ventana de entrada fija de aproximadamente 4 segundos; audios mas largos deben segmentarse.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero obliga a citar a los autores y respetar las licencias de los datos y componentes de origen (ASVspoof 2019 ODC-By, ASVspoof 5 CC BY 4.0, XLS-R Apache-2.0, SSL-AASIST y RawBoost MIT).
- Modelo con cero descargas y cero likes en el momento de la consulta; no ha pasado por validacion de la comunidad.
- No hay informacion sobre cuantizaciones ni formatos alternativos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/AdamKhoury3/voiceguard-run3
- Codigo y informe completo: https://github.com/adamkhouryedy2308-eng/voiceguard
