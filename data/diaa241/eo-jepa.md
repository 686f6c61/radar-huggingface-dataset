# Diaa241/EO-JEPA

## Resumen
EO-JEPA es un modelo de mundo latente (*world model*) condicionado por acciones desarrollado por Diaa Addeen Abuhani, Mohamed Atef Abouelhadid, Muhammad Akhtar Munir, Hiyam Debary, Fahad Shahbaz Khan y Salman Khan (MBZUAI Oryx). Su tarea es la prediccion de imagenes Sentinel-2 a horizontes de meses o anos: el estado latente representa la superficie terrestre y las variables meteorologicas diarias de ERA5-Land actuan como "acciones" que lo hacen evolucionar.
La arquitectura se apoya en un predictor bloque-causal de 12 bloques con anchura 384 y 3D RoPE, inicializado desde V-JEPA 2-AC (25 millones de parametros), que ejecuta el rollout integramente en espacio latente y solo decodifica a pixeles en la salida. La superficie se codifica con tokens semanticos de DOFA ViT-B/16 (congelado) y tokens decodificables del encoder de EO-VAE (congelado), con contexto de Tessera (embedding del ano anterior).
Es relevante porque introduce un enfoque JEPA para teledeteccion con evaluacion oficial EarthNetScore en las pistas IID/OOD, Extreme, Seasonal y EO-WM, con mejoras de +4,4 puntos ENS en la pista Seasonal de 700 dias frente al mejor modelo aprendido. El checkpoint pesa unos 0,9 GB en total (predictor de 100 MB y dos EO-VAE de 382 MB cada uno) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Predictor transformer bloque-causal con 3D RoPE, 12 bloques y anchura 384 (arquitectura V-JEPA 2-AC); encoder climatico \(g_\phi\); EO-VAE y DOFA ViT-B/16 congelados |
| Parametros totales | 25 M en el predictor \(f_\theta\); el resto de componentes (DOFA ViT-B/16, EO-VAE) no se detalla su numero de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el rollout usa fragmentos de 100 dias y se evalua hasta 700 dias; el encoder climatico consume 90 dias antecedentes en pasos de 10 dias |
| Tipos de cuantizacion | No disponible; pesos en punto flotante PyTorch (`torch.load` con `weights_only=True`) |
| Idiomas soportados | No disponible (datos geoespaciales, sin idioma natural) |
| Licencia | MIT para el predictor y el codigo; los ficheros EO-VAE derivan de EO-VAE (Apache-2.0) y se distribuyen con esos terminos; DOFA (CC-BY-4.0) no se redistribuye |
| Formato de pesos | `.pt` (diccionarios de tensores PyTorch), `stats.npz`, `config.yaml` |

## Arquitectura y entrenamiento
EO-JEPA modela la superficie terrestre como estado latente y el clima diario de ERA5-Land (15 variables agregadas en pasos de 10 dias, con 90 dias antecedentes) como accion. Por cada paso de 10 dias la entrada consta de 2 fotogramas Sentinel-2 de 128 x 128 pixeles a 20 m, mascara de nubes, DEM, fecha y el embedding Tessera del ano anterior como contexto de superficie. DOFA ViT-B/16 (bloques 4, 8 y 12, congelado) produce tokens semanticos \(z_k\) de 2304 dimensiones por parche; el encoder de EO-VAE (congelado, afinado previamente una vez) produce tokens decodificables \(v_k\) de 2 x 128 dimensiones por parche. El predictor \(f_\theta\) (12 bloques, anchura 384, bloque-causal, 3D RoPE, inicializado desde V-JEPA 2-AC, semilla 0) hace el rollout completo en espacio latente y el decoder EO-VAE solo se aplica en la salida para pasar de \(\hat v\) a reflectancia (R, G, B, NIR). Los horizontes largos se resuelven con rollout fragmentado en tramos de 100 dias.
El checkpoint publicado incluye `eo_jepa_predictor.pt` (100 MB, con encoder climatico, proyeccion de contexto Tessera y cabezas de salida), `eo_jepa_aligned.pt` (382 MB, decoder EO-VAE alineado a los pronosticos del predictor sobre cubos de entrenamiento de EarthNet2021, usado para los resultados principales) y `eoeva_finetuned.pt` (382 MB, EO-VAE afinado en EarthNet2021 con decoder congelado; su encoder genera los tokens \(v_k\) y es identico al de la version alineada). Se incluyen estadisticas de normalizacion para bandas, DEM, E-OBS y ERA5-Land (nota del autor: los valores de `sp` en `era5land/full/stats.npz` son 991,2 y 40,2 hPa por un error de redondeo de simple precision; deben usarse tal cual porque el predictor se entreno con ellos). No se proporcionan detalles del numero de tokens de entrenamiento ni de si se empleo RLHF o DPO.

## Capacidades
- Pronostico de imagenes Sentinel-2 (R, G, B, NIR) a horizontes de meses a anos con resolucion de 20 m y parches de 128 x 128 pixeles.
- Modelado de mundo latente condicionado por acciones: el clima observado de ERA5-Land impulsa la evolucion del estado de la superficie.
- Rollout fragmentado de 100 dias que permite horizontes largos (evaluados hasta 700 dias).
- Incorporacion de contexto temporal anual mediante embeddings Tessera del ano anterior.
- Condicionamiento en datos auxiliares: mascara de nubes, DEM y fecha.
- Evaluacion con la metrica oficial EarthNetScore (ENS) y metricas derivadas DHR y PDC.
- Naturaleza determinista: no genera ensembles ni distribuciones de probabilidad.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Seguimiento de vegetacion a largo plazo: generar pronosticos de reflectancia en el NIR y bandas visibles a 100, 200 o 700 dias para estudiar la respuesta de la cubierta vegetal a series meteorologicas conocidas.
- Analisis de eventos extremos: usando la pista Extreme de EarthNet2021 (200 dias), evaluar como la superficie responde a episodios climaticos extremos cuando se le suministran las variables ERA5-Land observadas.
- Investigacion sobre modelos de mundo en teledeteccion: comparar arquitecturas JEPA frente a enfoques generativos en espacio de pixeles sobre los bancos EarthNet2021 y EO-WM.
- Estudios de cambio interanual: aprovechar las metricas DHR (0,760) y PDC (0,587) en pares estacionales para analizar cambios ano a ano de la superficie con el contexto Tessera.
- Estudio de sensibilidad climatica regional: alimentar el encoder climatico con series ERA5-Land sinteticas o contrafactuales para explorar respuestas de la vegetacion en Europa a 20 m.
- Validacion de pipelines de datos geoespaciales: reproducir la preparacion de datos (Sentinel-2, ERA5-Land, Tessera) y las evaluaciones oficiales como referencia de calidad para otros modelos de pronostico de superficie terrestre.

## Benchmarks y rendimiento
Resultados publicados en la model card para el checkpoint de semilla 0 con decoder alineado:

| Benchmark | Metrica | EO-JEPA |
|---|---|---|
| EarthNet2021 IID (100 d) | ENS | 0,329 |
| EarthNet2021 OOD (100 d) | ENS | 0,320 |
| EarthNet2021 Extreme (200 d) | ENS | 0,282 |
| EarthNet2021 Seasonal (700 d) | ENS | 0,263 |
| EO-WM Extreme Summer | ENS | 0,271 |
| EO-WM Seasonal pairs | ENS / DHR / PDC | 0,317 / 0,760 / 0,587 |

Comparaciones declaradas por el autor frente al mejor modelo aprendido en cada pista:

| Pista | EO-JEPA | Mejor modelo aprendido | Diferencia |
|---|---|---|---|
| Seasonal (700 d) | ENS 0,263 | ENS 0,219 | +4,4 puntos ENS |
| Extreme (200 d) | ENS 0,282 | ENS 0,274 | +0,8 puntos ENS |
| Extreme Summer (EO-WM) | ENS 0,271 | ENS 0,254 | +1,7 puntos ENS |
| EO-WM cambio interanual (PDC) | 0,587 | 0,294 | ~2x correlacion |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el predictor pesa 100 MB (25 M parametros) y cada EO-VAE 382 MB, de modo que la carga completa de pesos en fp32 ronda 0,9 GB; el consumo real dependera de la resolucion de los cubos y de la longitud del rollout.
- GPU recomendadas: no especificadas por el autor; el quickstart usa `WorldModel.load(..., "cuda")`. Por tamano de pesos, cualquier GPU consumer moderna puede albergar el modelo en memoria.
- Cabe en GPU consumer: si, segun el tamano de pesos (0,9 GB en total), aunque el rendimiento real no esta documentado.
- Opciones de despliegue: codigo propio en PyTorch del repositorio `mbzuai-oryx/EO-JEPA`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el pipeline es "other", no generacion de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
Los modelos comparados en el paper son los mejores modelos aprendidos de EarthNet2021 y EO-WM reportados por el autor. No se dispone de tabla comparativa completa con parametros, contexto y licencia de cada alternativa:

| Modelo | Tipo | Parametros | Contexto | ENS Seasonal (700 d) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EO-JEPA | JEPA predictivo latente condicionado por clima | 25 M (predictor) | Rollout en tramos de 100 d | 0,263 | MIT (predictor); Apache-2.0 (EO-VAE) | Hugging Face + GitHub |
| Mejor modelo aprendido en EarthNet2021 Seasonal | No detallado en la informacion proporcionada | No disponible | No disponible | 0,219 | No disponible | No disponible |
| Mejor modelo aprendido en EarthNet2021 Extreme | No detallado | No disponible | No disponible | 0,274 | No disponible | No disponible |
| Mejor modelo aprendido en EO-WM Extreme Summer | No detallado | No disponible | No disponible | 0,254 | No disponible | No disponible |

## Limitaciones y advertencias
- Los pronosticos estan impulsados por el clima ERA5-Land observado del periodo de pronostico (protocolo EarthNet), por lo que miden como sigue la superficie al clima conocido, no habilidad operativa de prediccion meteorologica.
- El modelo es determinista y subestima las caidas de vegetacion mas pronunciadas (no modela incertidumbre ni ensembles).
- Entrenamiento y evaluacion cubren Europa a 20 m; la transferencia a otras regiones no se ha probado.
- No se redistribuye DOFA ViT-B/16 (CC-BY-4.0) ni los pesos base de EO-VAE (Apache-2.0): deben descargarse de sus fuentes originales mediante `scripts/download_weights.py`, lo que introduce dependencias externas y obligaciones de atribucion.
- Los ficheros EO-VAE derivados se rigen por Apache-2.0, no por la licencia MIT del predictor.
- Las estadisticas de ERA5-Land en `era5land/full/stats.npz` contienen un error de redondeo de simple precision en la presion superficial (991,2 y 40,2 hPa frente a 972,8 y 36,0 hPa en doble precision) y no deben sustituirse, porque el predictor se entreno con esos valores.
- Los archivos `.pt` se cargan con `torch.load(..., weights_only=True)`; verificar la procedencia de los pesos en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Diaa241/EO-JEPA
- Paper (arXiv): https://arxiv.org/abs/2611.41220
- Pagina del proyecto: https://mbzuai-oryx.github.io/EO-JEPA/
- Codigo: https://github.com/mbzuai-oryx/EO-JEPA
- Dataset EarthNet2021: citado en la model card como `earthnet2021` (sin enlace directo en la informacion proporcionada)
- Pesos dependientes:
  - DOFA ViT-B/16: `earthflow/DOFA` (CC-BY-4.0), descarga via script del repositorio
  - EO-VAE base: `nilsleh/eo-vae` (Apache-2.0), descarga via script del repositorio
