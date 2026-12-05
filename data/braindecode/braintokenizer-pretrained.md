# braindecode/braintokenizer-pretrained

## Resumen

braintokenizer-pretrained es el tokenizador VQ-VAE de la familia BrainOmni para senales de electroencefalografia (EEG) y magnetoencefalografia (MEG), empaquetado para su uso con la clase `BrainTokenizer` de la libreria braindecode. No es un modelo de lenguaje: convierte ventanas temporales de actividad cerebral en secuencias de tokens discretos (y viceversa), actuando como la pieza de tokenizacion sobre la que se construyen modelos generativos de senal cerebral. Lo publica el equipo de braindecode (grupo de investigacion en neurotecnologia, con raices en el laboratorio de Robin Tibor Schirrmeister y Tonio Ball) como conversion de los pesos originales del proyecto OpenTSLab/BrainOmni.

El modelo es relevante porque la tokenizacion discreta de senales neurofisiologicas es el paso previo para aplicar arquitecturas tipo transformer generativo al cerebro, de forma analoga a como los tokenizadores de audio o de imagen habilitan modelos multimodales. Al estar integrado en braindecode, permite cargar los pesos con `from_pretrained` y encadenarlos a pipelines de decodificacion existentes sin reimplementar la conversion.

Con 6.100.966 parametros (unos 6,1 millones), es un modelo muy ligero, pensado para ejecutarse en CPU o en GPU de consumo, y su interes no esta en el rendimiento aislado sino en servir de componente base reutilizable. La licencia MIT y la disponibilidad de safetensors facilitan su adopcion tanto en investigacion como en prototipos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VQ-VAE (encoder, cuantizador residual VQ y decoder) sobre senales EEG/MEG |
| Parametros totales | 6.100.966 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de senal definida por la configuracion de entrada; no se especifica en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos en float32 y bfloat16 verificados en la conversion) |
| Idiomas soportados | no aplica (modelo de senal cerebral, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors y pytorch_model.bin, con config.json |

## Arquitectura y entrenamiento

Se trata de un VQ-VAE (vector-quantized variational autoencoder) con un encoder que comprime la senal EEG/MEG en una representacion latente, un cuantizador residual (residual VQ) que discretiza esa representacion en tokens y un decoder que reconstruye la senal a partir de los tokens. La model card menciona que la version original incluia un predictor de mascara usado solo durante el preentrenamiento, que se elimina en la conversion a braindecode. La entrada espera senales a 256 Hz con el preprocesamiento del codigo de los autores, y requiere informacion de canales (`chs_info`) con posiciones de sensores para EEG y orientaciones de bobinas para MEG; la configuracion por defecto asume 19 canales EEG del sistema 10-20, pero es solo un valor por defecto.

El preentrenamiento se realizo sobre un conjunto amplio de datasets publicos de EEG y MEG, entre ellos MEG-MASC (27 hablantes de ingles, KIT de 208 canales), OMEGA (444 sujetos sanos y 200 pacientes en reposo), Cam-CAN CC700 (unos 700 sujetos, Elekta de 306 canales), THINGS-MEG, el dataset de narrativa MEG de Armeni et al. (3 sujetos, CTF de 275 canales) y multiples accesiones de OpenNeuro/NEMAR que cubren tareas cognitivas, estimulacion, epilepsia pediatrica, musica y estados de reposo. La model card no detalla el numero total de tokens de entrenamiento ni si se aplicaron etapas de ajuste fino con RLHF/DPO (no aplicable en este dominio). La conversion desde el checkpoint original de OpenTSLab/BrainOmni preserva las salidas de forma exacta (diferencia maxima absoluta de 0.0 en float32 y bfloat16) y almacena la cache RoPE como pares (cos, sin) con seno cero, replicando el comportamiento del codigo liberado.

## Capacidades

- Tokenizacion y detokenizacion de senales EEG y MEG: convierte ventanas de senal en secuencias de tokens discretos y reconstruye la senal original desde esos tokens.
- Soporte multimodal dentro del dominio neurofisiologico: maneja tanto EEG como MEG, con metadatos de canales especificos para cada modalidad.
- Integracion con braindecode: carga directa mediante `BrainTokenizer.from_pretrained` y compatible con el ecosistema de modelos y pipelines de la libreria.
- Generalizacion entre montajes: la configuracion por defecto es de 19 canales EEG 10-20, pero acepta `chs_info` con otras geometrias de sensores y bobinas.
- Base para modelos generativos de senal cerebral: los tokens producidos pueden alimentar modelos autorregresivos o de difusion sobre actividad cerebral.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Preprocesamiento tokenizado en pipelines de decodificacion: usar el tokenizador para transformar registros EEG/MEG en secuencias discretas que alimenten clasificadores o modelos generativos, aprovechando la integracion nativa con braindecode.
- Compresion de senal neurofisiologica: almacenar o transmitir registros como indices de tokens en lugar de muestras float32, reduciendo el volumen de datos en estudios longitudinales o de telemetria.
- Investigacion en modelos generativos de cerebro: emplear los tokens como vocabulario para entrenar transformers autorregresivos que sinteticen o completen senales EEG/MEG.
- Aumento de datos para entrenamiento: generar variantes tokenizadas de senales existentes para ampliar datasets pequenos en tareas de clasificacion (por ejemplo, deteccion de estados cognitivos o patologias).
- Estandarizacion entre laboratorios: al aceptar `chs_info` con posiciones de sensores y orientaciones de bobinas, permite procesar registros de distintos equipos (KIT, CTF, Elekta) con el mismo tokenizador.
- Prototipos en interfaces cerebro-computador: tokenizar en tiempo casi real senales de 256 Hz para alimentar clasificadores ligeros en aplicaciones de BCI, dado el reducido tamano del modelo (6,1 M de parametros).
- Docencia y experimentacion: servir como ejemplo reproducible de VQ-VAE aplicado a senales biomedicas dentro del ecosistema braindecode.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la equivalencia numerica de la conversion (diferencia maxima absoluta de 0.0 frente al checkpoint original en float32 y bfloat16), no metricas de reconstruccion, precision de tokenizacion ni rendimiento en tareas aguas abajo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 para los 6,1 M de parametros; en la practica, el consumo lo dominan las activaciones de la ventana de senal, no los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se pueden usar A100 o H100, aunque no son necesarias.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la via documentada es braindecode con PyTorch (`BrainTokenizer.from_pretrained`); requiere una version de braindecode posterior a 1.8.1. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros tokenizadores EEG/MEG comparables ni datos de rendimiento que permitan una comparacion rigurosa. El unico punto de referencia citado es el checkpoint original de OpenTSLab/BrainOmni, del que este modelo es una conversion con salidas identicas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Dependencia de metadatos de canales: sin `chs_info` correcto (posiciones de sensores EEG u orientaciones de bobinas MEG), la tokenizacion puede ser incorrecta; la configuracion por defecto de 19 canales 10-20 es solo un valor de partida.
- Preprocesamiento obligatorio: la entrada debe estar a 256 Hz y seguir el preprocesamiento del codigo de los autores; desviarse de ese pipeline degrada la calidad de la reconstruccion.
- Sesgos de los datos de preentrenamiento: el corpus esta dominado por estudios de laboratorio con poblaciones concretas (adultos sanos en su mayoria, con algunos conjuntos pediatricos y de pacientes); el comportamiento en montajes, poblaciones o equipos no representados no esta caracterizado.
- Riesgo de perdida de informacion: como todo VQ-VAE, la discretizacion es con perdida; la model card no publica metricas de error de reconstruccion que permitan acotar esa perdida.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el rendimiento clinico; no debe usarse como dispositivo medico sin validacion regulatoria.
- Version de libreria: requiere braindecode posterior a 1.8.1; versiones anteriores no cargaran el checkpoint correctamente.
- Sin datos de benchmarks: no hay evidencia publicada en la informacion disponible sobre su rendimiento en tareas aguas abajo, por lo que cualquier evaluacion en produccion debe hacerse de forma local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/braintokenizer-pretrained
- Checkpoint original de OpenTSLab/BrainOmni: https://huggingface.co/OpenTSLab/BrainOmni
- Documentacion de `BrainTokenizer` en braindecode: https://braindecode.org/stable/generated/braindecode.models.BrainTokenizer.html
- Paper de referencia (arXiv 2505.18185): https://arxiv.org/abs/2505.18185
- NEMAR: https://nemar.org
- OpenNeuro: https://openneuro.org
- MEG-MASC (OSF): https://osf.io/ag3kj/
- OMEGA: https://www.mcgill.ca/bic/resources/omega
- Cam-CAN: https://cam-can.mrc-cbu.cam.ac.uk/dataset/
- OpenNeuro ds002680: https://openneuro.org/datasets/ds002680
- OpenNeuro ds002721: https://openneuro.org/datasets/ds002721
- OpenNeuro ds003555: https://openneuro.org/datasets/ds003555
- OpenNeuro ds003682: https://openneuro.org/datasets/ds003682
- OpenNeuro ds003775: https://openneuro.org/datasets/ds003775
- OpenNeuro ds004107: https://openneuro.org/datasets/ds004107
- OpenNeuro ds004148: https://openneuro.org/datasets/ds004148
- OpenNeuro ds004078: https://openneuro.org/datasets/ds004078
- OpenNeuro ds004186: https://openneuro.org/datasets/ds004186
- OpenNeuro ds004212: https://openneuro.org/datasets/ds004212
- OpenNeuro ds004276: https://openneuro.org/datasets/ds004276
- OpenNeuro ds004330: https://openneuro.org/datasets/ds004330
