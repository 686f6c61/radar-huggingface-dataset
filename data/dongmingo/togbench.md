# Dongmingo/togbench

## Resumen

TOGBench es un repositorio de pesos asociado al articulo "TOGBench: Benchmarking and Improving Tiny-Object Generation Fidelity in Aerial Imagery" (WACV 2027), desarrollado por Chanhwi Jeong, Dongmin You y Seungwook Kim y publicado bajo el usuario de Hugging Face Dongmingo. No es un modelo generativo unico, sino un conjunto de checkpoints que incluye dos LoRA de OminiControl sobre FLUX.1-dev (uno con perdida base y otro con Layout-Weighted Loss, W = 3) y tres detectores de objetos pequenos ajustados sobre AI-TOD-v2 (YOLO26x, Dome-DETR y DQ-DETR).

El problema que aborda es la generacion de objetos muy pequenos en imagenes aereas, un escenario donde los modelos de difusion texto-a-imagen suelen perder fidelidad estructural. El benchmark propone metricas de evaluacion (CLAG y Detectability, entre otras) y una modificacion de la funcion de perdida para mejorar la generacion de objetos pequenos condicionada por layout. El repositorio ocupa 1,1 GB y se distribuye con licencias mixtas, lo que obliga a revisar los terminos de cada fichero individualmente antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de OminiControl sobre FLUX.1-dev (generadores); YOLO26x, Dome-DETR y DQ-DETR (detectores) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Mixta segun fichero: FLUX.1 [dev] Non-Commercial License para los LoRA; AGPL-3.0 para YOLO26x; Apache-2.0 para Dome-DETR; sin licencia declarada para DQ-DETR |
| Formato de pesos | safetensors (LoRA), .pt (YOLO26x), .pth (Dome-DETR y DQ-DETR) |

## Arquitectura y entrenamiento

Los generadores son adaptadores LoRA de OminiControl montados sobre FLUX.1-dev, un modelo de difusion de tipo transformer (DiT) con flujo rectificado. La variante `TOGBENCH_baseline_omini_step9000.safetensors` se entrena con la perdida estandar, mientras que `TOGBENCH_lwl_w3_omini_step9000.safetensors` incorpora Layout-Weighted Loss con peso W = 3, una modificacion que pondera las regiones de layout para reforzar la fidelidad de objetos pequenos en imagenes aereas. Ambos checkpoints corresponden al paso 9000 de entrenamiento.

Los detectores se ajustan sobre el conjunto AI-TOD-v2, orientado a objetos pequenos en imagenes aereas. YOLO26x se usa como detector principal (Det4), Dome-DETR como alternativa Apache-2.0 y DQ-DETR (Huang et al., ECCV 2024) para reproducir la metrica Detectability. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de difusion).

## Capacidades

- Generacion de imagenes aereas condicionada por layout mediante LoRA sobre FLUX.1-dev.
- Mejora de la fidelidad de objetos pequenos gracias a Layout-Weighted Loss (W = 3).
- Evaluacion de fidelidad de generacion con metricas del benchmark TOGBench (CLAG, Detectability, etc.).
- Deteccion de objetos pequenos en imagenes aereas con YOLO26x, Dome-DETR y DQ-DETR ajustados sobre AI-TOD-v2.
- Reproduccion de resultados del articulo mediante scripts de scoring del repositorio GitHub.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue.

## Casos de uso

- Evaluacion de modelos de difusion en dominio aereo: usar los checkpoints como referencia para medir la fidelidad de generacion de objetos pequenos con las metricas de TOGBench y comparar variantes de perdida (base frente a LWL).
- Investigacion en generacion condicionada por layout: emplear los LoRA de OminiControl sobre FLUX.1-dev para experimentar con control espacial en imagenes aereas y analizar el efecto de W = 3.
- Reproduccion de resultados del articulo WACV 2027: descargar los ficheros con `weights/download.sh` y ejecutar los scripts de scoring del repositorio para validar las cifras publicadas.
- Deteccion de objetos pequenos en imagenes aereas: usar `aitod_yolo26x_best.pt` como detector ajustado sobre AI-TOD-v2 en pipelines de vision por computador.
- Comparativa de detectores para objetos pequenos: evaluar Dome-DETR y DQ-DETR frente a YOLO26x sobre el mismo conjunto AI-TOD-v2 para elegir el detector mas adecuado segun licencia y rendimiento.
- Generacion de datos sinteticos para aumento de datos: producir imagenes aereas con objetos pequenos controlados por layout para complementar datasets de entrenamiento de detectores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite al articulo WACV 2027 y al repositorio GitHub para las cifras de evaluacion, pero no se incluyen tablas numericas en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, los LoRA sobre FLUX.1-dev requieren cargar el modelo base FLUX.1-dev (del orden de decenas de GB en precision completa) y suelen ejecutarse en GPU con al menos 16-24 GB de VRAM segun cuantizacion, pero el repositorio no publica cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio proporciona un script `weights/download.sh` para descargar los ficheros y verificar SHA256SUMS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusion y detectores).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TOGBench (este repo) | LoRA sobre FLUX.1-dev + detectores | no disponible | no disponible | Mixta segun fichero | Hugging Face + GitHub |
| FLUX.1-dev | Modelo de difusion base | no disponible | no disponible | FLUX.1 [dev] Non-Commercial | Hugging Face |
| OminiControl | LoRA de control sobre FLUX.1-dev | no disponible | no disponible | segun FLUX.1-dev | GitHub / Hugging Face |
| YOLO26x (Ultralytics) | Detector de objetos | no disponible | no aplica | AGPL-3.0 | Ultralytics |
| Dome-DETR | Detector de objetos pequenos | no disponible | no aplica | Apache-2.0 | GitHub |
| DQ-DETR | Detector de objetos pequenos | no disponible | no aplica | sin licencia declarada | GitHub |

No se dispone de datos numericos de rendimiento para establecer una comparativa cuantitativa con alternativas; la comparativa anterior es estructural y de licencias.

## Limitaciones y advertencias

- Licencias mixtas: cada fichero mantiene los terminos de su modelo de origen. Los LoRA derivan de FLUX.1-dev y quedan sujetos a la FLUX.1 [dev] Non-Commercial License, por lo que no se permite uso comercial de esos pesos sin autorizacion.
- `aitod_yolo26x_best.pt` se distribuye bajo AGPL-3.0 (Ultralytics), con las obligaciones de copyleft que ello implica.
- El checkpoint de DQ-DETR no tiene licencia declarada por sus autores; el repositorio lo comparte solo para reproducir la metrica Detectability en investigacion y solicita a los autores que aclaren los terminos. No debe usarse en produccion sin resolver esa incertidumbre.
- El repositorio no es un modelo listo para inferencia directa: requiere clonar el repositorio GitHub, descargar los pesos y ejecutar los scripts de scoring.
- Dominio muy especifico (imagenes aereas y objetos pequenos); no se documenta comportamiento fuera de ese dominio.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- El articulo esta asociado a WACV 2027, por lo que parte de los resultados pueden no estar aun revisados o publicados en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Dongmingo/togbench
- GitHub del proyecto: https://github.com/Dongmingo/togbench
- Repositorio DQ-DETR (Huang et al., ECCV 2024): https://github.com/hoiliu-0801/dq-detr
- Cita del articulo: Jeong, Chanhwi; You, Dongmin; Kim, Seungwook. "TOGBench: Benchmarking and Improving Tiny-Object Generation Fidelity in Aerial Imagery". WACV 2027.
