# gprof/gprof_nn

## Resumen

GPROF-NN 3D es una red neuronal convolucional para la recuperación de precipitación a partir de observaciones pasivas de microondas (PMW) de los sensores de la constelación GPM. Lo desarrollan Simon Pfreundschuh, Paula J. Brown y Christian D. Kummerow, y se publica en Hugging Face bajo el identificador `gprof/gprof_nn` con licencia MIT. No es un modelo de lenguaje: es un modelo científico de teledetección cuya entrada son temperaturas de brillo y variables auxiliares, y cuya salida son estimaciones de precipitación en superficie y perfiles de hidrometeoros.

La arquitectura combina información espacial (2D) y espectral (1D) mediante convoluciones, lo que le permite explotar simultáneamente la estructura de la escena y las bandas del sensor. La versión publicada es un prototipo temprano de lo que será GPROF V8, según la propia model card. Es relevante ahora porque sustituye el enfoque estadístico clásico de GPROF V7 por aprendizaje profundo, con menor error, mayor correlación y mayor resolución efectiva frente al algoritmo convencional, según la documentación del autor.

El repositorio ocupa 7,3 GB, coherente con un modelo de tamaño medio-alto en PyTorch. La model card no detalla número de parámetros, longitud de contexto (no aplica) ni idiomas (no aplica).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional con ramas espacial 2D y espectral 1D |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de teledetección, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | No disponible (framework PyTorch; tamano del repo 7,3 GB) |

## Arquitectura y entrenamiento

El modelo es una CNN que procesa temperaturas de brillo de sensores PMW junto con ángulos de incidencia terrestres e información auxiliar de estado atmosférico y superficial (temperatura superficial, humedad). La doble rama 2D+1D le permite modelar tanto la correlación espacial entre píxeles como la firma espectral de cada banda, algo crítico para separar señal de precipitación de fondo superficial y atmosférico.

El entrenamiento usa observaciones satelitales junto con verdad terreno colocalizada (GPM DPR, pluviómetros, datos de reanálisis), con normalización, control de calidad y aumento de datos. El optimizador es AdamW y la función de pérdida es regresión por cuantiles, lo que permite estimar la distribución de la precipitación y no solo un valor puntual. Se entrenó en una única GPU A100 y los hiperparámetros no se ajustaron exhaustivamente, según reconoce el autor.

## Capacidades

- Estimación de precipitación en superficie a partir de radiancias PMW de los sensores de la constelación GPM.
- Recuperación de perfiles verticales de hidrometeoros.
- Explotación conjunta de información espacial (2D) y espectral (bandas 1D).
- Regresión por cuantiles: salida probabilística, no solo una estima puntual.
- Integración con variables auxiliares atmosféricas y superficiales.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Estimación operativa de lluvia global: alimentar productos de precipitación a partir de los radiómetros PMW de la constelación GPM, sustituyendo el algoritmo GPROF convencional con menor sesgo y mayor correlación.
- Hidrología y gestión de recursos hídricos: usar las estimaciones cuantílicas para modelar caudales y balances hídricos con incertidumbre explícita.
- Predicción de eventos extremos: la mayor resolución efectiva declarada por el autor ayuda a detectar estructuras convectivas intensas.
- Investigación climática: generar series homogéneas de precipitación multianual a partir de archivos de radiancias PMW.
- Asimilación en modelos numéricos: los perfiles de hidrometeoros y las estimaciones de superficie sirven como observación asimilable.
- Validación cruzada con radar terrestre: el paper asociado evalúa el modelo frente a mediciones de radar sobre EE. UU. y el Pacífico.
- Prototipado de GPROF V8: usar esta versión como base para experimentos de la comunidad IPWG antes del lanzamiento oficial.

## Benchmarks y rendimiento

Métricas de evaluación declaradas en la model card: sesgo, MSE, MAE, coeficiente de correlación y SMAPE, comparando con el algoritmo GPROF convencional. La documentación afirma menores errores, mayor correlación y mayor resolución efectiva, pero no incluye cifras numéricas en la información disponible.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo pesa 7,3 GB, por lo que la inferencia en precisión completa requiere del orden de 8-16 GB de VRAM, y menos si se cuantiza.
- GPU recomendadas: el entrenamiento se realizó en 1 A100; para inferencia, A100, H100, L40S o RTX 4090 son adecuadas.
- GPU de consumo: probablemente cabe en RTX 3090/4090 (24 GB) en precisión completa; con cuantización podría caber en GPUs de 8-12 GB.
- Despliegue: implementación en PyTorch vía `ipwgml/ipwgml_models`; no consta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo científico de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPROF-NN 3D | CNN 2D+1D | Aprendizaje profundo sobre PMW | MIT | Hugging Face / GitHub |
| GPROF V7 (convencional) | Bayesiano | Bases de datos de perfiles | No disponible en la información | Operativo en NASA GPM |
| GPROF V8 (futuro) | No disponible | Sucesor de este prototipo | No disponible | No disponible |

No se dispone de datos numéricos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad a sesgos específicos de cada sensor, según la propia model card.
- Es un prototipo temprano, no la versión final de GPROF V8; el rendimiento puede cambiar.
- El rendimiento varía según el régimen climático.
- Requiere datos auxiliares y colocalización de calidad; no es un modelo plug-and-play para texto.
- No es un modelo de lenguaje: no responde a prompts, no genera texto ni código.
- Licencia MIT permite uso comercial, pero la validación científica debe hacerse con datasets independientes como recomienda el autor.
- No se han publicado hiperparámetros ni pesos detallados en la model card; la reproducibilidad depende del repositorio `ipwgml_models`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gprof/gprof_nn
- Repositorio GitHub: https://github.com/simonpf/gprof_nn
- Implementación externa (IPWG ML working group): https://github.com/ipwgml/ipwgml_models
- Paper asociado (AMT 2024): https://amt.copernicus.org/articles/17/515/2024/
- DOI: https://doi.org/10.5194/amt-17-515-2024
