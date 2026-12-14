# mahf708/vit-interp-e3sm

## Resumen

vit-interp-e3sm es una familia de emuladores neuronales del modelo climatico E3SMv3 (atmosfera a 1 grado, configuracion AMIP) desarrollada por mahf708. Cada version del modelo es un Vision Transformer que recibe el estado atmosferico en un instante dado y predice su tendencia a 6 horas vista, lo que permite integrar el sistema hacia delante mediante rollouts autoregresivos. El objetivo declarado no es solo predecir, sino ser un objeto de estudio interpretable: el autor lo construye para analizar cabezas de atencion, circuitos de aristas (Vi-CD) y tests de leyes fisicas (LAWFUL) con la herramienta exege.

El modelo base es deliberadamente sencillo: parches de 4x4 grados que generan 4050 tokens, embedding posicional aprendido, 8 bloques pre-LayerNorm con 6 cabezas de atencion global y dimension 384, y un decodificador lineal. Con solo 16,2 millones de parametros, la version v1 establece un punto de partida "casi vanilla"; las versiones posteriores (v2, v3, v4, v7, v8, v10) incorporan correcciones de conservacion, estocasticidad, arquitectura 3D tipo ViViT y filtros de disipacion de estado hasta lograr estabilidad en simulaciones de decadas.

La relevancia actual es doble: por un lado, demuestra que un transformer de escala minima puede emular la dinamica de un modelo climatico acoplado con habilidad de pronostico a 5-10 dias; por otro, su diseno orientado a interpretabilidad lo convierte en un banco de pruebas para estudiar que aprende realmente una red neuronal sobre fisica atmosferica. Es un artefacto de investigacion en desarrollo, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (v1-v7); ViViT-style 3D con atencion horizontal y vertical separada (v8, v10) |
| Parametros totales | 16,2 M (v1-v7); 14,4 M (v8, v10) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4050 tokens (v1-v7); 9 x 4050 = 36.450 tokens (v8, v10) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo climatico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

Las versiones v1 a v7 comparten un transformer de 8 bloques pre-LayerNorm con 6 cabezas de atencion global y dimension 384, sobre parches de 4x4 grados que producen 4050 tokens. La entrada son 34 campos prognosticos (presion superficial, temperatura superficial; temperatura, viento zonal, viento meridional y agua total en 8 niveles) mas 5 forzamientos; la salida es la tendencia a 6 horas. El estado se propaga externamente y las correcciones de conservacion se aplican fuera de la red. La version v8 cambia a una arquitectura 3D tipo ViViT: un token por nivel (8 niveles atmosfericos mas un nivel superficial), con 4 cabezas de atencion horizontal y 2 verticales en cada bloque, posiciones horizontales rotatorias y embedding antialiasing.

El entrenamiento evoluciona por versiones. v1 usa datos de 2000-2009 con MSE y rollouts de 1, 4 y 8 pasos. v2 amplia a 1980-2009, anade 10 salidas diagnosticas, correctores estilo ACE en la perdida, convolucion de salida 3x3, EMA y ruido de entrada. v3 introduce estocasticidad mediante LayerNorms condicionadas por ruido (32 dimensiones por token, inicializacion a cero) y CRPS sobre ensembles de 2 miembros. v4 entrena con rollouts de longitud aleatoria (4-16 pasos) y gradiente solo en el ultimo paso. v7 incorpora la puntuacion de energia espectral de ACE, rollouts de 4-24 pasos, desplazamientos aleatorios de subparches y el embedding antialiased de STRATA. v10 continua v8 con CRPS ponderado por area, una penalizacion sobre el sesgo de tendencia global de temperatura y agua, y un filtro de Shapiro meridional de octavo orden (eps 0,02) aplicado en cada paso antes de los correctores.

## Capacidades

- Emulacion de la dinamica atmosferica de E3SMv3: predice la tendencia a 6 horas de 34 campos prognosticos.
- Pronostico a corto y medio plazo: habilidad de 1 a 10 dias, con ACC a 5 dias de hasta 0,93 en presion superficial (v8/v10).
- Simulacion climatica multidecadal: v10 mantiene estabilidad mas de 50 anos con deriva inferior a 0,02 K/decada por nivel.
- Generacion de ensembles estocasticos (v3, v4, v7, v8, v10) mediante ruido condicionado y `Emulator.ensemble`.
- Interpretabilidad nativa: hooks, analisis de cabezas de atencion y circuitos Vi-CD con exege.
- Tests de leyes fisicas con LAWFUL sobre el comportamiento interno de la red.
- No soporta tool calling, agentes, vision general ni capacidades multilingues; es un modelo de regresion fisica.

## Casos de uso

- Emulacion rapida de E3SMv3 para experimentos de sensibilidad: sustituir el modelo fisico completo por el emulador en estudios que requieran muchas simulaciones de pocos dias, reduciendo el coste computacional en ordenes de magnitud.
- Investigacion de interpretabilidad en modelos climaticos: analizar que cabezas de atencion capturan patrones fisicos (ondas, gradientes termicos) usando los hooks y circuitos Vi-CD con exege.
- Generacion de ensembles de pronostico a 10 dias: usar `Emulator.ensemble` para producir miembros estocasticos y estimar la incertidumbre del pronostico con dispersion calibrada (spread/skill cercano a 0,95 en v3).
- Validacion de leyes de conservacion: aplicar los tests LAWFUL para verificar si la red respeta invariantes fisicos y comparar con las correcciones externas de conservacion.
- Simulaciones climaticas largas de bajo coste: con v10 y su receta de inferencia (disipacion de estado mas filtro de costura), ejecutar decadas de clima sintetico para estudiar variabilidad y respuesta a forzamientos.
- Docencia y prototipado: al tener 16 M de parametros y pesos ligeros, sirve como ejemplo didactico de emulacion neuronal de sistemas fisicos en cursos de machine learning cientifico.
- Benchmarking de tecnicas de estabilizacion: comparar las recetas de v1 a v10 (EMA, ruido de entrada, filtros, jitter de parches) como referencia para otras emulaciones climaticas.

## Benchmarks y rendimiento

Resultados de ACC a 5 dias sobre el ano 2010 (PS / T_7 / U_3 / V_3):

| Version | Parametros | ACC 5 dias (PS / T_7 / U_3 / V_3) | Notas |
|---|---|---|---|
| v1 | 16,2 M | 0,87 / 0,84 / 0,83 / 0,78 | Base casi vanilla |
| v2 | 16,2 M | 0,92 / 0,89 / 0,87 / 0,84 | Correctores ACE, ruido de entrada |
| v3 | 16,2 M | 0,92 / 0,89 / 0,86 / 0,83 | Estocastico, mejor habilidad a 10 dias |
| v4 | 16,2 M | 0,89 / 0,86 / 0,84 / 0,80 | Rollouts largos, estable un ano |
| v7 | 16,2 M | 0,89 / 0,85 / 0,83 / 0,79 | Con jitter y filtro; clima realista 6,6-10 anos |
| v8 | 14,4 M | 0,93 / 0,90 / 0,88 / 0,85 | 3D ViViT, mejor pronosticador |
| v10 | 14,4 M | como v8 dentro de 0,01 a 5 dias | Estable mas de 50 anos |

Para v10 se reporta un RMSE de temperatura media temporal en T_3 de 0,19 K y una correlacion anual de temperatura superficial con E3SM de 0,98.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 16,2 M de parametros (unos 65 MB de pesos), mas el estado de activaciones de 4050 tokens; el repositorio ocupa 1,6 GB porque incluye multiples versiones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; para barridos de ensembles o rollouts largos conviene una RTX 4090, A100 o H100.
- Cabe holgadamente en GPU consumer e incluso en CPU para pasos individuales.
- Opciones de despliegue: PyTorch nativo mediante el repositorio vit-interp (`vit_interp.playground.load`, `vit_interp.emulator.Emulator`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit-interp-e3sm | 14,4-16,2 M | 4050 tokens (36.450 en v8/v10) | Emulador ViT de E3SMv3, interpretabilidad | no disponible | Hugging Face |
| Emuladores climaticos tipo ACE | no disponible | no disponible | Emulador neuronal de alta resolucion | no disponible | no disponible |
| Modelos de downscaling climatico basados en CNN | no disponible | no disponible | Superresolucion de campos climaticos | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un artefacto de investigacion en desarrollo, no un modelo listo para produccion ni para toma de decisiones climaticas.
- Las ejecuciones libres derivan tras varios meses en las primeras versiones (v2 se vuelve humeda y fria); solo v10 mantiene estabilidad multidecadal.
- v3 y v4 son estocasticos: cada llamada a `Emulator.step` genera ruido nuevo salvo que se fije con `generator=` o `noise=`.
- v7 requiere jitter de parches y filtro de costura para rollouts superiores a unas semanas.
- Los datos de entrenamiento (salidas de E3SMv3) no se incluyen en el repositorio.
- La licencia no esta especificada, lo que impide confirmar condiciones de uso comercial.
- No hay informacion sobre sesgos, alucinacion en sentido linguistico ni cobertura idiomatica, al no ser un modelo de lenguaje.
- La resolucion de 1 grado y los parches de 4x4 limitan la representacion de fenomenos de escala fina.

## Enlaces

- Hugging Face: https://huggingface.co/mahf708/vit-interp-e3sm
- Resultados, explorador de arquitectura y notebooks: https://web.lcrc.anl.gov/public/e3sm/diagnostic_output/ac.ngmahfouz/vit-interp/
- Repositorio exege: https://github.com/mahf708/exege
