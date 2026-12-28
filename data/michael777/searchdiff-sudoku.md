# michael777/searchdiff-sudoku

## Resumen

SearchDiff Sudoku es el punto de control de un modelo de difusion discreta enmascarada entrenado especificamente para la tarea de razonamiento simbolico de Sudoku, publicado por el usuario michael777 y asociado al articulo "Search-Augmented Masked Diffusion Models for Constrained Generation" (arXiv:2602.02727). El modelo forma parte del framework de inferencia SearchDiff, que aumenta el proceso de eliminacion de ruido inverso con busqueda sin requerir entrenamiento adicional.

Arquitectonicamente, se trata de un modelo de difusion discreta enmascarada con un denoiser GPT-2 de 3 capas, 12 cabezas de atencion, 384 dimensiones ocultas y un vocabulario de solo 31 tokens. El checkpoint corresponde al paso de entrenamiento 230.000 y se distribuye en formato PyTorch (`pytorch_model.bin`) bajo licencia Apache 2.0.

Su relevancia es acotada pero especifica: no es un modelo de lenguaje general, sino una pieza de reproduccion para los experimentos de Sudoku del articulo. Requiere la implementacion personalizada de modelo y tokenizer del repositorio SearchDiff para funcionar, y no puede cargarse directamente con un pipeline estandar de Transformers. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion discreta enmascarada con denoiser GPT-2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`) |

Datos adicionales del denoiser: 3 capas, 12 cabezas de atencion, 384 dimensiones ocultas, vocabulario de 31 tokens, checkpoint del paso 230.000.

## Arquitectura y entrenamiento

El modelo es un diffusion model discreto enmascarado. En lugar de generar tokens de forma autorregresiva, aplica un proceso de eliminacion de ruido sobre una secuencia con posiciones enmascaradas; el denoiser es un transformer GPT-2 pequeno (3 capas, 12 cabezas, 384 dimensiones) con un vocabulario de 31 tokens, disenado para codificar el tablero de Sudoku y los simbolos asociados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion destacable no esta en el checkpoint en si, sino en el framework SearchDiff que lo acompana: un metodo de inferencia sin entrenamiento (training-free) que incorpora busqueda en el proceso de denoising inverso, con soporte para decodificacion Best-of-N y busqueda local. El rendimiento depende de la configuracion de busqueda y del scorer de restricciones especifico de la tarea.

## Capacidades

- Razonamiento simbolico restringido a la tarea de Sudoku, con la codificacion espanola propia del repositorio.
- Generacion mediante difusion discreta enmascarada, no autorregresiva.
- Soporte de decodificacion Best-of-N y busqueda local a traves de la implementacion SearchDiff.
- Integracion con un scorer de restricciones especifico de tarea para guiar la generacion.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agentes ni razonamiento multi-paso general.
- No dispone de capacidades multilingues ni de vision o audio.
- No es un modelo de proposito general y no debe emplearse como modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados del articulo SearchDiff: descargar el checkpoint y ejecutar el launcher `infer_sudoku_small.sh` sobre el repositorio para validar los experimentos de Sudoku publicados en arXiv:2602.02727.
- Investigacion en difusion discreta enmascarada: usar el checkpoint como punto de partida para experimentos con otros metodos de decodificacion o scripts de busqueda sobre la misma codificacion de tarea.
- Desarrollo de scorers de restricciones: el modelo permite evaluar como distintos scorers y configuraciones de busqueda afectan a la tasa de resolucion de Sudoku en un regimen de inferencia controlado.
- Experimentos comparativos busqueda frente a decodificacion estandar: habilitar o deshabilitar Best-of-N y busqueda local para medir el efecto de la busqueda en el proceso de denoising inverso.
- Docencia en generacion restringida: ejemplo minimo, con vocabulario de 31 tokens, para ilustrar difusion discreta y decodificacion guiada por restricciones en un entorno con recursos reducidos.
- Extension de la tarea simbolica: adaptar la codificacion y el scorer a otros puzzles o restricciones de la misma naturaleza y reutilizar el denoiser GPT-2 entrenado como base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo arXiv:2602.02727 para los resultados experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; dado el tamano del denoiser (3 capas, 12 cabezas, 384 dimensiones) y un vocabulario de 31 tokens, cabe esperar requisitos muy reducidos, pero no se dispone de cifras oficiales.
- GPU recomendadas: no disponibles. El launcher de inferencia se distribuye como script `sbatch`, lo que sugiere ejecucion en un cluster con gestor de trabajos SLURM.
- GPU de consumo: no disponible. Por la configuracion del denoiser es plausible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: unicamente la implementacion personalizada del repositorio SearchDiff; no es compatible con vLLM, llama.cpp, Ollama ni TGI por requerir modelo y tokenizer propios. Tampoco debe cargarse con el pipeline `text-generation` estandar de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables en la misma categoria (difusion discreta para Sudoku u otras tareas de razonamiento simbolico).

## Limitaciones y advertencias

- Altamente especializado: entrenado y evaluado solo para la tarea de Sudoku y la codificacion del repositorio SearchDiff; no funciona como modelo de lenguaje general.
- Requiere codigo personalizado: necesita el modelo y tokenizer del repositorio SearchDiff, y no es cargable con el pipeline `text-generation` estandar.
- Rendimiento dependiente de la configuracion: los resultados varian segun la configuracion de busqueda y el scorer de restricciones usado en inferencia.
- No se ha publicado informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera de la tarea.
- No se ha evaluado ni documentado el comportamiento multilingue (idiomas no disponibles).
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se ha documentado el uso pretendido mas alla de la investigacion; utilice el modelo bajo su propia responsabilidad en produccion.
- Repositorio sin validacion de la comunidad (0 descargas, 0 likes) y publicado el 2026-12-28; considere que puede cambiar o eliminarse.
- La citation del articulo indica que el modelo forma parte de un trabajo de investigacion todavia en forma de preprint.

## Enlaces

- Hugging Face: https://huggingface.co/michael777/searchdiff-sudoku
- Articulo: https://arxiv.org/abs/2602.02727
- Repositorio de codigo SearchDiff: https://github.com/Tahuubinh/searchdiff
