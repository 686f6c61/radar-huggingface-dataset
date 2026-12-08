# fjktkm/flowvecfont-str-s

## Resumen

FVF-STR/S (FlowVecFont small) es un modelo generativo de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka (repositorio `fjktkm`). Su funcion es generar el contorno vectorial de un glifo (un caracter concreto) imitando el estilo de una tipografia de referencia. Para ello recibe como condicion cuatro glifos de muestra de la fuente objetivo y un identificador de caracter, y produce el trazado vectorial correspondiente en ese mismo estilo.

El modelo se basa en flow matching latente: un transformer de 12 capas y 384 de anchura predice un campo de flujo en el espacio latente de un VAE de fuentes vectoriales (FVF-VAE, 14M de parametros, congelado durante el entrenamiento). Los latentes generados se decodifican a contornos vectoriales mediante dicho VAE. El conjunto completo suma unos 88M de parametros, incluyendo el VAE.

Es relevante por su enfoque: en lugar de generar mapas de bits o glifos rasterizados, opera directamente sobre geometria vectorial, lo que encaja con los flujos de produccion tipografica reales (formatos de contorno como los usados en fuentes OpenType). El modelo se distribuye con licencia MIT y el codigo de evaluacion e inferencia esta disponible en GitHub. La fecha de publicacion en Hugging Face es de diciembre de 2026 y el articulo asociado es arXiv:2611.32327.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (flow matching latente) sobre VAE de fuentes vectoriales |
| Parametros totales | 88M (incluye VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por 4 glifos de referencia + ID de caracter) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (genera glifos por ID de caracter, no texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`.ckpt`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas, anchura 384, 6 cabezas de atencion y FFN de 1536, entrenado con flow matching en el espacio latente del FVF-VAE. La condicion de estilo se aporta mediante cuatro glifos de referencia de la fuente objetivo, y la condicion de caracter mediante el identificador del caracter a generar. El VAE decodifica los latentes resultantes a contornos vectoriales. El entrenamiento se extendio durante 1M de pasos.

Los datos de entrenamiento proceden de Google Fonts, fijado en el commit `47d54ca1`, que el repositorio de codigo incluye como submódulo. El modelo no redistribuye las fuentes. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo generativo de geometria).

## Capacidades

- Generacion de glifos vectoriales en el estilo de una fuente de referencia a partir de cuatro glifos de muestra.
- Generacion condicionada por identificador de caracter (no por prompt de texto).
- Salida en forma de contornos vectoriales (geometria), no de imagenes rasterizadas.
- Evaluacion reproducible sobre los splits SFSC y UFSC mediante el codigo oficial.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de procesamiento de lenguaje natural.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado de tipografias: dado un conjunto de cuatro glifos de muestra de una fuente en desarrollo, generar el resto del repertorio para revisar el estilo antes de dibujar los contornos definitivos.
- Extension de fuentes existentes: completar glifos ausentes en alfabetos o juegos de caracteres de una tipografia ya existente manteniendo la coherencia estilistica.
- Localizacion de fuentes: generar glifos de alfabetos adicionales (por ejemplo, cirilico o griego) a partir de muestras del alfabeto latino de la misma fuente.
- Creacion de fuentes variables o derivadas: producir variantes de estilo a partir de referencias y evaluar su consistencia geometrica con las metricas CD, L1, SSIM, LPIPS y FID reportadas.
- Investigacion en generacion vectorial: usar el modelo como linea base reproducible en experimentos de flow matching aplicado a graficos vectoriales.
- Generacion de iconografia y simbolos vectoriales: reutilizar el pipeline latente para formas vectoriales condicionadas por referencia, siempre que se adapte el VAE y el condicionamiento.
- Evaluacion comparativa de metodos de generacion de fuentes: emplear los splits SFSC y UFSC y las metricas del articulo para comparar propuestas nuevas.

## Benchmarks y rendimiento

Resultados de generacion en los splits de test reportados en el articulo:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0279 | 0.0688 | 0.8091 | 0.1554 | 35.09 | 3.11 |
| UFSC | 0.0285 | 0.0734 | 0.8000 | 0.1628 | 40.43 | 3.85 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de generacion de fuentes vectoriales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 88M de parametros totales, la inferencia en precision completa requiere del orden de 1 GB o menos, aunque el VAE y el pipeline de decodificacion vectorial anaden overhead.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; una RTX 3060 o superior es suficiente.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: el codigo oficial usa `uv` y checkpoints de PyTorch Lightning; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de generacion de fuentes vectoriales.

## Limitaciones y advertencias

- El modelo genera geometria de glifos, no texto: no es un modelo de lenguaje y no procesa prompts en lenguaje natural.
- Depende de cuatro glifos de referencia de calidad; referencias pobres o atipicas degradan el estilo generado.
- Tasa de fallos reportada del 3,11 % (SFSC) y 3,85 % (UFSC): algunos glifos no se generan correctamente y requieren revision manual.
- No se documentan sesgos, pero el entrenamiento sobre Google Fonts puede introducir sesgos estilisticos hacia las familias y alfabetos sobrerrepresentados en ese corpus.
- Riesgo de artefactos geometricos (autointersecciones, contornos abiertos) no cuantificado en la informacion disponible.
- Licencia MIT permite uso comercial, pero las fuentes de entrenamiento (Google Fonts) no se redistribuyen y su uso debe respetar las licencias individuales de cada familia.
- No hay informacion sobre cuantizacion ni sobre soporte de formatos distintos del checkpoint de PyTorch Lightning.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjktkm/flowvecfont-str-s
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Articulo (arXiv): https://arxiv.org/abs/2611.32327
- Codigo (GitHub): https://github.com/fjktkm/flowvecfont
- Dataset de entrenamiento (Google Fonts, commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
