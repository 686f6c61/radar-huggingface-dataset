# fjktkm/flowvecfont-ref-l

## Resumen

FVF-REF/L (FlowVecFont Reference, variante Large) es un modelo de generación de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka. Resuelve la tarea de generar el contorno vectorial de un glifo a partir de dos condiciones: el estilo tipográfico (cuatro glifos de referencia de la fuente objetivo) y el carácter concreto a generar (cuatro glifos de referencia de ese mismo carácter). Forma parte del sistema FlowVecFont, en el que este modelo actúa como generador latente y un VAE independiente (FVF-VAE) se encarga de decodificar los latentes en contornos vectoriales.

Técnicamente es un transformer de 24 capas, anchura 1024, 16 cabezas y FFN de 4096, entrenado con flow matching latente durante 1 millón de pasos. El modelo declara 471M parámetros, cifra que incluye el VAE congelado de 14M. Se distribuye con licencia MIT y está pensado para evaluación sobre los splits de test del paper, no como una herramienta de generación de fuentes lista para producción.

Su relevancia es acotada: se publica como artefacto de investigación asociado al paper arXiv:2611.32327, sin descargas ni interacciones en el momento de redactar esta ficha, y con un pipeline no especificado en Hugging Face. Es un modelo de nicho para quienes trabajan en generación de gráficos vectoriales y tipografías con modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (flow matching latente) sobre latentes de un VAE |
| Parametros totales | 471M (incluye el VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es de generación de glifos, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 24 capas con anchura 1024, 16 cabezas de atención y FFN de 4096, que opera en el espacio latente definido por el FVF-VAE. La generación se formula como flow matching latente: el modelo aprende un campo de velocidades que transporta ruido hacia el latente del glifo objetivo, condicionado por dos conjuntos de referencias (cuatro glifos de estilo de la fuente y cuatro glifos del carácter objetivo). Los latentes resultantes se decodifican a contornos vectoriales mediante el VAE incluido, congelado durante el entrenamiento del generador.

El entrenamiento se realizó sobre Google Fonts en el commit `47d54ca1`, fijado como submódulo en el repositorio de código, durante 1 millón de pasos. La model card no detalla la composición exacta del dataset, el número de tokens ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de glifos vectoriales condicionada por estilo: produce el contorno de un carácter a partir de cuatro glifos de referencia de la fuente objetivo.
- Condicionamiento por carácter: utiliza cuatro glifos de referencia del mismo carácter para guiar la forma.
- Salida en contornos vectoriales mediante el decodificador FVF-VAE.
- Evaluación sobre cuatro splits de test (SFSC, SFUC, UFSC, UFUC) según las definiciones del repositorio de código.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- No dispone de capacidades multilingües en el sentido textual: trabaja con formas de glifos, no con texto.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Evaluación académica de generación de fuentes vectoriales: reproducción de los resultados del paper sobre los splits SFSC, SFUC, UFSC y UFUC mediante el comando `flow-ref test` del repositorio, útil para comparar frente a otros métodos de generación de glifos.
- Investigación en flow matching latente aplicado a gráficos vectoriales: el modelo sirve como referencia para estudiar cómo se comporta el flow matching en un espacio latente estructurado (contornos de glifos) en lugar de imágenes raster.
- Extensión de familias tipográficas en entornos de diseño experimental: dado un conjunto de cuatro glifos de una fuente, generar caracteres adicionales para prototipado, siempre con revisión humana por la tasa de fallo declarada (entre 1,94 % y 2,34 %).
- Estudio de decodificación latente a vectores: al separar generador (FVF-REF/L) y decodificador (FVF-VAE), permite analizar por separado los errores de modelado latente y los de reconstrucción vectorial.
- Benchmarking de modelos de generación de fuentes: sus métricas CD, L1, SSIM, LPIPS, FID y tasa de fallo sobre cuatro splits proporcionan una base cuantitativa para comparar métodos futuros.
- Docencia y divulgación sobre modelos generativos para gráficos vectoriales: el pipeline reproducible con `uv` y la CLI de Hugging Face facilita montar entornos de demostración controlados.

## Benchmarks y rendimiento

Resultados de test reportados en el paper y en la model card:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0238 | 0.0529 | 0.8416 | 0.1166 | 14.80 | 1.94 |
| SFUC | 0.0236 | 0.0536 | 0.8394 | 0.1178 | 15.34 | 2.07 |
| UFSC | 0.0244 | 0.0560 | 0.8353 | 0.1216 | 16.59 | 2.34 |
| UFUC | 0.0240 | 0.0572 | 0.8319 | 0.1233 | 18.86 | 2.28 |

No se han publicado en la información disponible comparaciones numéricas con otros modelos en estos mismos splits.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 471M parámetros totales (14M de ellos en el VAE congelado), la inferencia en precisión completa requiere del orden de 2 GB solo para pesos, más activaciones y el decodificador VAE.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer de gama media-alta (por ejemplo, RTX 3060 de 12 GB o superior) debería ser suficiente para inferencia en FP32/FP16, aunque no hay confirmación oficial.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo, pero no está verificado en la documentación.
- Opciones de despliegue: el flujo oficial es el repositorio `fjktkm/flowvecfont` con `uv` y la CLI de Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de generación vectorial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de generación de fuentes vectoriales con flow matching latente en la documentación proporcionada. La model card no incluye comparativas con alternativas. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Tasa de fallo no nula: entre el 1,94 % y el 2,34 % de las generaciones fallan según los splits reportados, por lo que la salida requiere validación.
- Uso previsto de investigación: la model card orienta el uso a evaluar la generación en los splits de test, no a producción.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero el entrenamiento se limita a Google Fonts en un commit concreto, lo que puede infrarepresentar estilos tipográficos ausentes de ese corpus.
- Riesgo de alucinación en el sentido de generar contornos incorrectos o mal formados para caracteres o estilos poco representados.
- Dependencia del FVF-VAE: la calidad final depende del decodificador, distribuido por separado.
- Restricciones de licencia: MIT permite uso comercial, pero el dataset de entrenamiento (Google Fonts) no se redistribuye y cada fuente tiene su propia licencia; verificar antes de reutilizar salidas.
- Sin datos de cuantización ni de contexto: no se documentan formatos GGUF ni ventanas de contexto, lo que limita su integración en stacks de inferencia convencionales.
- Idiomas no disponibles: el modelo no procesa texto, por lo que la ausencia de idiomas declarados no es un defecto sino una característica del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-ref-l
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Código (GitHub): https://github.com/fjktkm/flowvecfont
- Dataset Google Fonts (commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
- Documentación de `uv`: https://docs.astral.sh/uv/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
