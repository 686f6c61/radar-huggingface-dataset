# fjktkm/flowvecfont-vae

## Resumen

FVF-VAE es el autoencoder variacional (VAE) transformer del proyecto FlowVecFont (FVF), desarrollado por Takumu Fujioka y Gouhei Tanaka. Su funcion es codificar el contorno vectorial de un glifo, expresado como hasta 256 comandos de dibujo, en un espacio latente compacto de 32 tokens de 16 dimensiones, y reconstruirlo de vuelta a partir de ese latente. No es un modelo generativo por si mismo: es el componente de compresion y reconstruccion sobre el que operan los modelos de flow matching de la familia FVF.

El checkpoint tiene 14 millones de parametros y un encoder y decoder de 12 capas cada uno, con anchura 192, 3 cabezas de atencion y FFN de 768. Se entreno durante 400K pasos sobre glifos de Google Fonts. Su relevancia practica es acotada pero clara: cualquier flujo de generacion de fuentes vectoriales necesita un latente fiable, y este VAE reporta errores de reconstruccion muy bajos (SSIM de 0,9945-0,9947 y L1 de 0,0031-0,0034) en los cuatro splits de evaluacion del paper.

Se distribuye bajo licencia MIT, con un repositorio de 0,1 GB. Los modelos de flow de FVF ya incluyen una copia congelada de estos pesos, por lo que este checkpoint solo es necesario si se quiere evaluar o reutilizar la reconstruccion del VAE de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VAE (encoder y decoder de 12 capas, anchura 192, 3 cabezas, FFN 768) |
| Parametros totales | 14M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de hasta 256 comandos de dibujo, latente de 32 tokens x 16 dimensiones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de grafismo vectorial, no linguistico) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

El modelo es un VAE con encoder y decoder transformer simetricos de 12 capas, dimension de modelo 192, 3 cabezas de atencion y FFN de 768, para un total de 14M de parametros. La entrada es una secuencia de hasta 256 comandos de dibujo que describe el contorno de un glifo; el encoder la comprime a 32 tokens latentes de 16 dimensiones cada uno, y el decoder reconstruye la secuencia de comandos a partir de ese latente. El espacio latente resultante es el que consumen los modelos de flow matching de FlowVecFont para generar fuentes vectoriales.

El entrenamiento se realizo durante 400K pasos sobre el conjunto de Google Fonts fijado en el commit `47d54ca1`. La model card no detalla la composicion exacta del dataset, la funcion de perdida ni si hubo tecnicas adicionales como regularizacion KL con annealing o aumento de datos. Los pesos del VAE se congelan y se incluyen dentro de cada modelo de flow de la familia FVF.

## Capacidades

- Codificacion de contornos de glifos vectoriales (hasta 256 comandos de dibujo) a un latente de 32 tokens x 16 dimensiones.
- Reconstruccion de la secuencia de comandos de dibujo a partir del latente, con alta fidelidad geometrica y visual segun las metricas del paper.
- Compresion de representaciones vectoriales de fuentes, util como espacio latente para modelos generativos de flow matching.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingues en el sentido linguistico.
- No dispone de modo de pensamiento, vision por imagen raster ni procesamiento de audio.

## Casos de uso

- Evaluacion de reconstruccion de glifos: el caso de uso documentado en la model card. Se descarga el checkpoint y se ejecuta `uv run vae test` con la configuracion `configs/model/tiny.yaml` para medir CD, L1, SSIM, LPIPS, FID y tasa de fallo en los splits SFSC, SFUC, UFSC y UFUC.
- Base para generacion de fuentes vectoriales: los modelos de flow de FlowVecFont generan en el espacio latente de este VAE; entender y validar el VAE es requisito para depurar la calidad de las fuentes generadas.
- Compresion de activos tipograficos: codificar un glifo de 256 comandos en 512 valores latentes (32 x 16) permite almacenar o transmitir representaciones compactas de fuentes antes de reconstruirlas.
- Interpolacion en espacio latente: al disponer de un latente continuo y de baja dimension, se pueden explorar mezclas entre glifos para estudiar variaciones de estilo, siempre que se valide la fidelidad de la reconstruccion.
- Investigacion en representaciones vectoriales: el checkpoint sirve como punto de partida o linea base para comparar otros autoencoders de grafismo vectorial con las mismas metricas del paper.
- Integracion en pipelines de diseno tipografico asistido: un sistema que necesite reconstruir o normalizar contornos vectoriales puede usar el VAE como modulo de codificacion y decodificacion dentro de un flujo mayor, con la advertencia de que el modelo no genera por si solo.

## Benchmarks y rendimiento

Resultados de reconstruccion en test reportados en el paper:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0,0029 | 0,0031 | 0,9947 | 0,0045 | 0,09 | 0,00 |
| SFUC | 0,0029 | 0,0031 | 0,9947 | 0,0045 | 0,07 | 0,00 |
| UFSC | 0,0031 | 0,0034 | 0,9945 | 0,0047 | 0,06 | 0,00 |
| UFUC | 0,0031 | 0,0034 | 0,9945 | 0,0047 | 0,16 | 0,00 |

No se han publicado en la informacion disponible resultados comparativos frente a otros autoencoders de fuentes vectoriales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 14M de parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU consumer, incluso en CPU para evaluaciones puntuales.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.), y previsiblemente en CPU.
- Opciones de despliegue: el flujo documentado usa el repositorio `flowvecfont` con `uv` y PyTorch Lightning, cargando el checkpoint `model.ckpt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de autoencoders de fuentes vectoriales ni resultados frente a alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: solo codifica y reconstruye; para generar fuentes nuevas hace falta un modelo de flow de la familia FVF.
- La entrada esta limitada a 256 comandos de dibujo; glifos mas complejos podrian requerir truncado o no representarse con fidelidad.
- El latente es de 32 tokens x 16 dimensiones, una compresion agresiva; aunque las metricas de reconstruccion son altas, puede perder detalles finos en glifos muy complejos.
- Entrenado unicamente con Google Fonts en un commit concreto (`47d54ca1`); el rendimiento fuera de esa distribucion de estilos no esta documentado.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de las fuentes de Google Fonts usadas en el entrenamiento si se redistribuyen derivados.
- El checkpoint se distribuye como `model.ckpt` de PyTorch Lightning, no como safetensors ni GGUF; no hay versiones cuantizadas publicadas.
- La model card no documenta sesgos, tasa de alucinacion (no aplica en sentido linguistico) ni comportamiento multilingue.
- Los modelos de flow de FVF ya incluyen una copia congelada de estos pesos; descargar este checkpoint solo tiene sentido para evaluar o reutilizar el VAE de forma aislada.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-vae
- Pagina del proyecto: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- Google Fonts (commit de entrenamiento): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
