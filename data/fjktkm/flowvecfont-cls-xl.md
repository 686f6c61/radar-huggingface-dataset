# fjktkm/flowvecfont-cls-xl

## Resumen

FVF-CLS/XL (FlowVecFont Classification XL) es un modelo generativo de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka, publicado bajo licencia MIT. Su funcion es generar el contorno vectorial de un glifo a partir de dos condiciones discretas: un identificador de fuente (font ID) y un identificador de caracter (character ID). No genera texto ni imagenes raster; produce latentes que un VAE decodifica en contornos vectoriales.

El modelo emplea flow matching latente sobre una arquitectura transformer de 28 capas, anchura 1152, 16 cabezas de atencion y FFN de 4608, con 817 millones de parametros en total, incluido un VAE congelado de 14 millones. Se entreno durante 1 millon de pasos sobre el repositorio de Google Fonts (commit 47d54ca1).

Es relevante para tareas de generacion y completado de fuentes a escala: permite sintetizar glifos de una fuente a partir de su identidad, lo que resulta util en pipelines de diseno tipografico, localizacion de fuentes y creacion de familias tipograficas con cobertura de caracteres incompleta. El modelo se distribuye como checkpoint de PyTorch (model.ckpt, repositorio de 3,3 GB) y requiere el codigo del repositorio flowvecfont para su ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (flow matching latente) con VAE decodificador |
| Parametros totales | 817M (incluye VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (model.ckpt) |

Detalles adicionales de la arquitectura: 28 capas, anchura 1152, 16 cabezas de atencion, FFN de 4608. Condicionamiento por font ID y character ID. Entrenamiento de 1M pasos.

## Arquitectura y entrenamiento

FVF-CLS/XL es un modelo de flow matching latente. Dado un par (font ID, character ID), genera un latente que el FVF-VAE asociado decodifica en contornos vectoriales del glifo. La red principal es un transformer de 28 capas con anchura 1152, 16 cabezas y FFN de 4608; el VAE de 14M parametros permanece congelado durante el entrenamiento del modelo de flujo.

El entrenamiento se realizo durante 1 millon de pasos sobre Google Fonts en el commit 47d54ca1, fijado como submodulo en el repositorio de codigo. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables en este dominio). La innovacion principal es el uso de flow matching en espacio latente para generacion de fuentes vectoriales escalable, en lugar de modelos autorregresivos sobre comandos de contorno.

## Capacidades

- Generacion de glifos vectoriales condicionada por identidad de fuente y de caracter.
- Generacion de contornos vectoriales (outlines), no de imagenes raster ni de texto.
- Decodificacion de latentes a curvas vectoriales mediante el VAE FVF-VAE.
- Evaluacion sobre splits de test definidos en el repositorio (split SFSC).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en sentido linguistico; opera sobre IDs de caracter.
- No dispone de modo thinking, vision ni audio.
- No es un modelo conversacional ni de generacion de texto.

## Casos de uso

- Completado de familias tipograficas: dado el font ID de una fuente y los character IDs de glifos ausentes, generar los contornos vectoriales que faltan para ampliar la cobertura de caracteres de la familia.
- Localizacion de fuentes: generar glifos para caracteres de alfabetos adicionales manteniendo el estilo definido por el font ID, util en proyectos de tipografia multi-script.
- Prototipado tipografico: producir rapidamente glifos de prueba de una fuente durante el diseno, antes de la revision manual y el ajuste de contornos.
- Generacion de fuentes sinteticas para datasets: crear variaciones de glifos vectoriales para entrenar otros modelos de reconocimiento o de analisis tipografico.
- Investigacion en generacion vectorial: usar el modelo como linea base reproducible (checkpoint y codigo publicos) para comparar metodos de flow matching aplicados a graficos vectoriales.
- Aumento de datos para OCR y vision: sintetizar glifos vectoriales que luego se rasterizan para ampliar corpus de entrenamiento con estilos controlados por font ID.
- Evaluacion de metricas de similitud de formas: emplear las salidas del modelo junto con las metricas CD, L1, SSIM, LPIPS y FID reportadas para validar pipelines de comparacion de contornos.

## Benchmarks y rendimiento

Resultados de evaluacion reportados en la model card (split SFSC):

| Split | CD (menor mejor) | L1 (menor mejor) | SSIM (mayor mejor) | LPIPS (menor mejor) | FID (menor mejor) | Fallos (%) (menor mejor) |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0131 | 0.0347 | 0.8894 | 0.0657 | 5.86 | 0.55 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en forma de tabla de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 3,3 GB en disco y el modelo tiene 817M parametros, por lo que en precision completa (FP32) requeriria aproximadamente 3,3 GB solo para pesos, mas memoria para activaciones y el VAE.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, una GPU consumer con 8-12 GB de VRAM deberia ser suficiente en la mayoria de configuraciones.
- Cabe en GPU consumer: probablemente si, dado el tamano de parametros, aunque no se confirma en la documentacion.
- Opciones de despliegue: el flujo oficial usa el repositorio flowvecfont con `uv` y el comando `flow-cls test`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de generacion de fuentes vectoriales con los que contrastar parametros, contexto, rendimiento o licencia. La model card solo referencia el propio VAE (FVF-VAE) como componente asociado, no como alternativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FVF-CLS/XL | 817M (incl. VAE 14M) | no disponible | MIT | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo genera glifos condicionados por font ID y character ID; no puede generar fuentes para identidades no vistas si no estan representadas en el espacio de IDs entrenado.
- No es un modelo de lenguaje: no procesa ni genera texto, por lo que no aplican evaluaciones de razonamiento, codigo o matematicas.
- Riesgo de fallos en la generacion: la propia evaluacion reporta un 0,55 % de fallos en el split SFSC, lo que implica que una pequena fraccion de glifos puede no generarse correctamente.
- No se documentan sesgos especificos, pero el entrenamiento sobre Google Fonts puede reflejar la distribucion de estilos y coberturas de ese corpus, con menor representacion de scripts o estilos poco presentes.
- La licencia del modelo es MIT, pero los datos de entrenamiento (Google Fonts) no se redistribuyen y cada fuente tiene su propia licencia; el uso comercial de glifos generados debe revisarse segun la fuente de origen.
- El checkpoint se distribuye como model.ckpt de PyTorch y requiere el codigo del repositorio para su uso; no hay formatos GGUF ni integraciones con runtimes de inferencia estandar.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion sin pruebas propias.
- La fecha de creacion del repositorio (2026-12-08) y el identificador arXiv (2611.32327) deben verificarse en la fuente original antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-cls-xl
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Codigo (GitHub): https://github.com/fjktkm/flowvecfont
- README del codigo (definiciones de splits): https://github.com/fjktkm/flowvecfont#dataset
- Google Fonts (commit de entrenamiento): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
