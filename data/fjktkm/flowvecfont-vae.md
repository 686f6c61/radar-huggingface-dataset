# fjktkm/flowvecfont-vae

## Resumen

FVF-VAE (FlowVecFont VAE) es un autoencoder variacional basado en transformer desarrollado por Takumu Fujioka y Gouhei Tanaka, orientado a la representacion latente de contornos de glifos vectoriales. Convierte un glifo expresado como una secuencia de hasta 256 comandos de dibujo en 32 tokens latentes de 16 dimensiones, y es capaz de reconstruir el contorno original a partir de esa representacion comprimida. El modelo forma parte del proyecto FlowVecFont, cuyo objetivo es la generacion escalable de fuentes vectoriales mediante flow matching en el espacio latente.

La relevancia de esta checkpoint es instrumental: no genera fuentes por si misma, sino que define el espacio latente sobre el que operan todos los modelos de flujo de FlowVecFont. El paper indica que dichos modelos de flujo incluyen una copia congelada de estos pesos, por lo que este checkpoint solo es necesario para tareas de reconstruccion o para entrenar nuevos modelos de flujo sobre el mismo espacio latente.

Se trata de un modelo muy pequeno (14M parametros), con encoder y decoder de 12 capas, anchura 192, 3 cabezas de atencion y FFN de 768. El repositorio ocupa 0,1 GB y la licencia es MIT. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino secuencias de comandos de dibujo de glifos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VAE (encoder/decoder de 12 capas, anchura 192, 3 cabezas, FFN 768) |
| Parametros totales | 14M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 comandos de dibujo de entrada; latente de 32 tokens x 16 dimensiones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de glifos vectoriales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-VAE es un autoencoder variacional con encoder y decoder transformer. La entrada es una secuencia de hasta 256 comandos de dibujo que describen el contorno de un glifo; el encoder la comprime en un latente discreto de 32 tokens de 16 dimensiones, y el decoder reconstruye la secuencia de comandos a partir de ese latente. La eleccion de un latente compacto y estructurado permite que los modelos de flujo de FlowVecFont generen fuentes directamente en ese espacio, en lugar de operar sobre coordenadas o imagenes rasterizadas.

El entrenamiento se realizo durante 400K pasos sobre el corpus de Google Fonts en el commit `47d54ca1`. La model card no detalla la composicion exacta del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO (no aplicables en este dominio). La innovacion principal no reside en el VAE en si, sino en su papel como espacio latente compartido para la generacion de fuentes vectoriales mediante flow matching, lo que separa la fase de representacion de la fase generativa.

## Capacidades

- Codificacion de contornos de glifos vectoriales en un latente compacto de 32 tokens x 16 dimensiones.
- Reconstruccion de secuencias de hasta 256 comandos de dibujo a partir del latente.
- Reconstruccion de alta fidelidad: SSIM de 0,9945-0,9947 y LPIPS de 0,0045-0,0047 en los splits de test reportados.
- Tasa de fallo de reconstruccion del 0,00 % en todos los splits evaluados.
- Servicio como espacio latente para modelos de flujo generativos de fuentes (FlowVecFont).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en sentido linguistico; opera sobre glifos, no sobre texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reconstruccion y validacion de glifos: dado un conjunto de comandos de dibujo, el modelo permite comprobar la fidelidad de la representacion latente antes de entrenar un modelo de flujo, con metricas objetivas (CD, L1, SSIM, LPIPS, FID).
- Compresion de fuentes vectoriales: convertir glifos de hasta 256 comandos en latentes de 512 valores (32 x 16) para almacenamiento o transmision compacta, util en pipelines de distribucion de fuentes.
- Base para entrenamiento de modelos generativos de fuentes: al ser el espacio latente de referencia de FlowVecFont, sirve para entrenar o ajustar modelos de flow matching que generen glifos nuevos en ese mismo espacio.
- Interpolacion en espacio latente: los latentes de 32 x 16 permiten operaciones aritmeticas y de interpolacion entre estilos de glifos, util para exploracion de diseno tipografico.
- Investigacion en representacion de graficos vectoriales: el modelo es un banco de pruebas para estudiar autoencoders sobre secuencias de comandos de dibujo, con resultados de reconstruccion publicados y reproducibles.
- Evaluacion comparativa de VAEs para vectores: sus metricas en cuatro splits (SFSC, SFUC, UFSC, UFUC) permiten comparar frente a otras arquitecturas de codificacion de contornos.
- Generacion condicionada de alfabetos completos: combinado con los modelos de flujo del proyecto, permite generar juegos de glifos coherentes a partir de un subconjunto, aunque esta capacidad reside en los modelos de flujo, no en este checkpoint.

## Benchmarks y rendimiento

Resultados de reconstruccion reportados en el paper (valores menores es mejor en CD, L1, LPIPS, FID y tasa de fallo; mayores es mejor en SSIM):

| Split | CD | L1 | SSIM | LPIPS | FID | Fallos (%) |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0,0029 | 0,0031 | 0,9947 | 0,0045 | 0,09 | 0,00 |
| SFUC | 0,0029 | 0,0031 | 0,9947 | 0,0045 | 0,07 | 0,00 |
| UFSC | 0,0031 | 0,0034 | 0,9945 | 0,0047 | 0,06 | 0,00 |
| UFUC | 0,0031 | 0,0034 | 0,9945 | 0,0047 | 0,16 | 0,00 |

No se han publicado en la informacion disponible resultados comparativos frente a otros VAEs de fuentes vectoriales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con precision completa, dado el tamano de 14M parametros y una entrada maxima de 256 comandos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100. Una GTX 1650, RTX 3050 o superior es suficiente.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el repositorio oficial usa PyTorch Lightning y `uv`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de VAEs para fuentes vectoriales en la documentacion proporcionada. La model card no incluye comparaciones con alternativas. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FVF-VAE | 14M | 256 comandos / latente 32x16 | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo codifica y reconstruye; la generacion de fuentes nuevas requiere los modelos de flujo de FlowVecFont.
- Entrada limitada a 256 comandos de dibujo por glifo; glifos mas complejos podrian requerir truncado o simplificacion.
- Entrenado exclusivamente sobre Google Fonts en un commit concreto; puede generalizar mal a fuentes fuera de esa distribucion o a sistemas de dibujo con comandos no vistos.
- No procesa texto ni lenguaje natural; no debe evaluarse con metricas de modelos de lenguaje.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si puede producir reconstrucciones imperfectas en glifos atipicos, aunque la tasa de fallo reportada es del 0,00 % en los splits de test.
- Licencia MIT permite uso comercial, pero las fuentes de entrenamiento (Google Fonts) no se redistribuyen con el modelo; verificar las licencias de las fuentes de entrada si se usa para generar derivados.
- El checkpoint se distribuye como `model.ckpt` de PyTorch Lightning, no como safetensors ni GGUF; requiere el codigo del repositorio para cargarse.
- Sin datos publicados sobre sesgos, latencia o rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-vae
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Codigo (GitHub): https://github.com/fjktkm/flowvecfont
- Dataset (Google Fonts, commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
