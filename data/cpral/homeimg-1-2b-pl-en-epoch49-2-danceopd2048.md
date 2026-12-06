# cpral/HomeIMG-1.2B-PL-EN-epoch49.2-DanceOPD2048

## Resumen

HomeIMG-1.2B-PL-EN-epoch49.2-DanceOPD2048 es un generador de imagenes texto-a-imagen bilingue polaco-ingles desarrollado por el usuario independiente cpral. El modelo combina un denoiser DiT (diffusion transformer) de 1.246.802.432 parametros con un refiner de texto entrenable de 72,1 millones de parametros, condicionado por el codificador congelado Poziomka-Baza-2026-09-05. Se distribuye bajo licencia Apache 2.0 en formato safetensors y se integra en la libreria diffusers mediante el pipeline personalizado AuroraIMG2Pipeline.

El checkpoint parte de HomeIMG-1.2B-PL-EN-epoch49.2 y aplica 2048 pasos de destilacion on-policy (on-policy distillation, OPD) a 1024x1024 tomando como profesor a FLUX.2 [klein] base 4B de Black Forest Labs. La relevancia actual reside en que demuestra un flujo de destilacion de un modelo de difusion de 4B a uno de 1,2B usando hardware de consumo (siete RTX 3090 Ti) en unas 14 horas, con lo que reduce el coste de inferencia manteniendo el espacio latente del profesor.

La arquitectura es flow matching con rectified flow sobre un transformer de difusion, segun las etiquetas del repositorio. El modelo esta pensado para generacion de imagenes de 1024x1024 con 50 pasos de Euler, CFG 3 y time shift 6, aunque tambien admite CFG 1 como variante mas economica. El repositorio acumula 104 descargas y 1 me gusta en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con flow matching / rectified flow; refiner de texto entrenable de 72,1M |
| Parametros totales | 1.246.802.432 (denoiser) + 72,1M (refiner de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | no disponible; el profesor se ejecuto en int8, pero no se documentan cuantizaciones del checkpoint publicado |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EMA), libreria diffusers, custom_code |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) con formulacion de flow matching y rectified flow, condicionado por un refiner de texto entrenable de 72,1M de parametros sobre el codificador congelado Poziomka-Baza-2026-09-05. El denoiser tiene 1,24B de parametros y opera en el espacio latente de FLUX.2, compartido con el profesor. La generacion se realiza mediante integracion de Euler con time shift, y el checkpoint distribuido corresponde a la media exponencial de pesos (EMA) tras el paso 2048.

El entrenamiento base se hizo desde cero sobre imagenes de FLUX-Reason y captions en polaco e ingles. La etapa epoch49.2 continuo durante 2048 pasos x 576 imagenes (1.179.648 presentaciones, aproximadamente 0,2 epocas) con resoluciones de 256, 512 y 1024 y proporcion de tokens 1:1:4, con time shifts de 1,5, 3 y 6 respectivamente. Sobre esa base se aplico la destilacion on-policy: el alumno parte de ruido puro, ejecuta su propia trayectoria de Euler sin CFG adicional en una rejilla de 16 pasos con time shift 6, se selecciona un estado mediante u ~ Beta(1,1) e indice floor(16*u), el profesor Klein evalua ese estado con CFG 4 y el alumno ajusta su velocidad a la del profesor por MSE. Se completaron 2048 pasos x 48 trayectorias (98.304 trayectorias y consultas al profesor) a 1024x1024, con optimizacion Muon/CMuon a lr 1e-3 y AdamW en el resto, sincronizacion MuLoCo cada 32 pasos, en siete RTX 3090 Ti durante unas 14 horas. Las perdidas OPD finales reportadas son de aproximadamente 0,16-0,18 (ultimo paso 0,1759), que es un MSE frente al profesor y no una metrica de calidad de imagen. La evaluacion durante el proceso estuvo desactivada.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 con prompts en polaco e ingles.
- Generacion de fotografias de producto, comida, vehiculos y arquitectura con materiales e iluminacion convincentes, segun la evaluacion visual del autor.
- Generacion de acuarelas e ilustraciones.
- Soporte de dos niveles de CFG: CFG 3 (recomendado, formas mas nitidas y objetos mejor separados) y CFG 1 (variante mas economica).
- Integracion con diffusers mediante el pipeline personalizado AuroraIMG2Pipeline.
- No documenta tool calling, function calling, capacidades de agente, vision de entrada, audio ni modo de razonamiento explicito.
- No se documenta soporte multilingue mas alla de polaco e ingles.

## Casos de uso

- Generacion de imagenes de producto para e-commerce: el modelo produce fotografias de producto con materiales e iluminacion convincentes a 1024x1024, adecuado para catalogos y fichas de producto donde no se requiere texto legible en la imagen.
- Ilustracion editorial y de blog: admite acuarelas e ilustraciones, util para acompanar articulos con imagenes generadas a partir de prompts en polaco o ingles.
- Prototipado visual rapido en local: con 1,24B de parametros y pesos safetensors, es viable desplegarlo en hardware de consumo para iterar sobre conceptos visuales antes de pasar a un modelo mayor.
- Generacion bilingue para mercados polaco e ingles: permite usar el mismo modelo con prompts en ambos idiomas, util para equipos que trabajan en las dos lenguas sin cambiar de pipeline.
- Investigacion en destilacion de modelos de difusion: el checkpoint y la documentacion del proceso OPD sirven como referencia reproducible para estudiar destilacion on-policy con profesores de mayor tamano.
- Generacion de fondos y escenas de arquitectura: la evaluacion del autor senala resultados convincentes en arquitectura, util para maquetas y presentaciones.
- Experimentacion con pipelines diffusers personalizados: al requerir AuroraIMG2Pipeline, sirve para probar integraciones de pipelines custom en flujos de generacion propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion es visual sobre las rejillas publicadas y que no se midio FID, FD-DINOv2 ni ventaja frente al profesor, y que no se realizo una evaluacion sistematica de resoluciones inferiores tras la destilacion. La unica metrica numerica reportada es la perdida OPD final (MSE frente al profesor) de aproximadamente 0,16-0,18, con 0,1759 en el ultimo paso, que no es una medida de calidad de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,24B de parametros del denoiser mas el refiner y el codificador congelado, el peso en precision completa ronda varios GB y el repo completo ocupa 10,0 GB.
- GPU recomendadas: no documentadas por el autor; el entrenamiento se realizo en RTX 3090 Ti, lo que sugiere que la inferencia es viable en GPU de consumo de gama alta.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con suficiente VRAM para el pipeline completo, aunque no se publican requisitos minimos.
- Opciones de despliegue: diffusers con el pipeline personalizado AuroraIMG2Pipeline (custom_code); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de este tipo.
- Latencia y throughput estimados: no disponibles. La configuracion recomendada es de 50 pasos de Euler a 1024x1024, lo que condiciona el coste por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch49.2-DanceOPD2048 | 1,24B (denoiser) + 72,1M (refiner) | 1024x1024, 50 pasos Euler | apache-2.0 | Hugging Face, diffusers |
| FLUX.2 [klein] base 4B (profesor) | 4B | no disponible en la informacion | no disponible en la informacion | Hugging Face (black-forest-labs) |
| HomeIMG-1.2B-PL-EN-epoch49.2 (checkpoint previo) | 1,24B | 1024x1024 | no disponible en la informacion | Hugging Face (cpral) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la unica relacion documentada es que FLUX.2 [klein] base 4B actua como profesor en la destilacion y que epoch49.2 es el punto de partida del entrenamiento.

## Limitaciones y advertencias

- El autor advierte que la duplicacion de objetos no esta eliminada: en el ejemplo del astronauta en ingles aparecen dos cascos y en la rejilla de 36 prompts hay motocicletas fusionadas.
- Textos, etiquetas y logotipos suelen ser ilegibles o incorrectos.
- El conteo exacto, la anatomia, las manos y las caras en multitudes siguen siendo problematicos; un prompt de dos galletas produce tres.
- Algunas imagenes presentan zonas blandas, granulosas o apagadas, sin que las rejillas permitan atribuirlo con certeza al time shift o a la distribucion de consultas OPD.
- La evaluacion es visual sobre rejillas publicadas, no una medicion con FID ni FD-DINOv2, y no se ha evaluado sistematicamente en resoluciones inferiores tras la destilacion.
- El nombre del release no implica una reproduccion exacta de los ajustes de la publicacion DanceOPD: se uso Beta(1,1) en lugar de Beta(5,2) y se destila la velocidad en estados del alumno, no imagenes finales del profesor.
- La evaluacion durante el entrenamiento OPD estuvo desactivada, por lo que no hay validacion intermedia del proceso.
- El modelo solo declara soporte de polaco e ingles; no se documenta comportamiento en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el profesor tienen condiciones propias que deben verificarse por separado.
- El pipeline requiere codigo personalizado (AuroraIMG2Pipeline), lo que anade dependencia de la implementacion del autor para el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch49.2-DanceOPD2048
- Checkpoint previo epoch49.2: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch49.2
- Codificador congelado Poziomka-Baza-2026-09-05: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Modelo profesor FLUX.2 [klein] base 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset FLUX-Reason-6M: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Codigo de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
