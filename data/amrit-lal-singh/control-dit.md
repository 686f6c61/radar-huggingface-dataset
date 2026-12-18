# amrit-lal-singh/control.dit

## Resumen

`control.dit` es un repositorio de checkpoints de controladores basados en Diffusion Transformer (DiT) para robótica, publicado por el usuario de Hugging Face `amrit-lal-singh` bajo la etiqueta `robotics` y `diffusion-transformer`. El repositorio agrupa dos generaciones de controladores: los checkpoints `ctrl_85k`, `ctrl_ft1` y `ctrl_ft2` (un DiT de aproximadamente 150 millones de parámetros que consume imágenes de muñeca codificadas con C-RADIOv4, texto de comando con SigLIP2, slots de objeto y destino, y produce acciones relativas al efector final), y la generación `ctrl_v5`, con 390,5 millones de parámetros entrenados que incluye un alineador de percepción, un alineador de acción, un DiT de efector final y un DiT de ángulos articulares.

El modelo resuelve el problema de generar trayectorias de acción continuas para manipulación robótica a partir de observaciones visuales y comandos en lenguaje natural, dentro de un pipeline de tipo HVLA (visión-lenguaje-acción jerárquico). Es relevante porque publica los pesos en bruto junto con el estado del optimizador y la planificación de learning rate, lo que permite reanudar el entrenamiento, y porque reporta resultados del pipeline completo en el benchmark VLABench.

El repositorio ocupa 206,2 GB e incluye ficheros PyTorch pickle (`.pt`), no safetensors ni GGUF. La información pública disponible sobre arquitectura interna, datos de entrenamiento y licencia es muy limitada: la model card solo describe los checkpoints y una métrica de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para control robótico; en `ctrl_v5`, alineador de percepción, alineador de acción, DiT de efector final y DiT de ángulos articulares |
| Parametros totales | ~150M en la familia `ctrl_*` (ctrl_85k, ctrl_ft1, ctrl_ft2); 390,5M parámetros entrenados en `ctrl_v5` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en precisión de entrenamiento, formato pickle `.pt`) |
| Idiomas soportados | no disponible (el texto de comando se codifica con SigLIP2; no se detalla cobertura lingüística) |
| Licencia | other |
| Formato de pesos | PyTorch pickle (`.pt`); ficheros `ema_*.pt` (solo pesos EMA) y `keep_*.pt` (pesos crudos + optimizador + estado del schedule) |

## Arquitectura y entrenamiento

La familia `ctrl_*` es un controlador DiT de aproximadamente 150 millones de parámetros que toma como entrada una imagen de muñeca codificada con C-RADIOv4, el texto del comando codificado con SigLIP2, slots de objeto y de destino, y emite acciones relativas al efector final. Se publican tres variantes: `ctrl_85k` (run `ctrl_xl_ee_v2`, paso 85.000, modelo base), `ctrl_ft1` (run `ctrl_xl_ee_v2_ft1`, paso 73.333, fine-tune del EMA de 85k) y `ctrl_ft2` (run `ctrl_xl_ee_v3_ft2`, paso 74.500, fine-tune del EMA de 85k sobre el índice v3, indicado como modelo actual y usado con `--weights raw`).

La generación `ctrl_v5` (run `control_v5_both`, 2026-12-07) amplía el diseño a 390,5 millones de parámetros entrenados, con un alineador de percepción, un alineador de acción, un DiT de efector final y un DiT de ángulos articulares. Se publican cuatro checkpoints: `keep_0045704.pt` y `ema_0045704.pt` (paso 45.704, 5.850.112 filas, finales) y `keep_0032000.pt` y `ema_0032000.pt` (paso 32.000, 4.096.000 filas, anteriores a la caída de learning rate, pensados para reanudar entrenamiento). Los encoders congelados y la tabla de texto no se incluyen en el repositorio. La carga se realiza mediante `load_v5_ckpt(path, device, weights="ema"|"raw", dit="ee"|"joint")` de `hvla/eval/ctrl_policy.py`. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de acciones robóticas continuas relativas al efector final a partir de imagen de muñeca y comando textual.
- Control de ángulos articulares mediante un DiT específico en `ctrl_v5` (`dit="joint"`), además del DiT de efector final (`dit="ee"`).
- Condicionamiento multimodal: imagen de muñeca (C-RADIOv4), texto de comando (SigLIP2) y slots de objeto y destino.
- Soporte de dos modos de pesos: EMA y crudos (`weights="ema"` o `weights="raw"`).
- Reanudación de entrenamiento desde checkpoints intermedios con estado de optimizador y schedule incluidos.
- Capacidades multilingües: no disponibles en la información pública.
- Tool calling, agentes, modo de razonamiento explícito, visión general o audio: no disponibles; el modelo es específico de control robótico.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el controlador DiT de efector final genera acciones relativas a partir de la imagen de muñeca, adecuado para tareas de pick-and-place donde la realimentación visual de corto alcance es crítica.
- Ejecución de comandos en lenguaje natural sobre un brazo robótico: el condicionamiento con texto SigLIP2 permite traducir instrucciones como "coloca la taza en la bandeja" en trayectorias de efector final sin reentrenar el codificador de texto.
- Control articular de robots de múltiples grados de libertad: el DiT de ángulos articulares de `ctrl_v5` (`dit="joint"`) permite generar consignas articulares directamente, útil en robots con cinemática conocida.
- Investigación en políticas de difusión para robótica: los checkpoints `keep_*` incluyen optimizador y estado del schedule, lo que permite reproducir el entrenamiento o continuarlo desde el paso 32.000 antes de la caída de learning rate.
- Evaluación comparativa en benchmarks de manipulación: el pipeline VLABench reportado (400 episodios, 5 pistas × 10 tareas × 8) sirve como referencia para comparar variantes de checkpoint (191/400 en 4,096M y en el fichero final; 199/400 en el checkpoint de 5,376M no publicado).
- Integración en un pipeline HVLA jerárquico: el repositorio `hvla` referenciado en la model card (`docs/controller/TODO.md`, `docs/changes/2026-11-18_controller_finetune-ft2-index-v3.md`) documenta el flujo de evaluación y fine-tuning, útil para equipos que quieran adaptar el controlador a un índice de objetos propio (índice v3 en `ctrl_ft2`).
- Fine-tuning sobre dominios específicos: al publicarse el EMA base de 85k y sus fine-tunes `ft1` y `ft2`, es posible partir de `ctrl_85k` y reproducir el esquema de adaptación a nuevos índices de objetos.

## Benchmarks y rendimiento

| Evaluación | Configuración | Resultado |
|---|---|---|
| VLABench, pipeline completo | 400 episodios (5 pistas × 10 tareas × 8, una ejecución cada una), EMA, DiT de efector final | 191 / 400 con checkpoint de 4,096M filas; 191 / 400 con el fichero final de 5,850,112 filas; 199 / 400 con checkpoint de 5,376M filas (no publicado) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa por tamaño de parámetros, un modelo de ~150M en fp32 ocupa del orden de 0,6 GB de pesos y uno de 390,5M del orden de 1,6 GB, sin contar encoders congelados (C-RADIOv4, SigLIP2) ni estado de inferencia de difusión, que no se detallan.
- GPU recomendadas: no disponible. El repositorio no especifica GPU de referencia; por tamaño, cabría en GPUs de consumo, pero la model card no lo confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: carga mediante PyTorch pickle con `load_v5_ckpt(path, device, weights, dit)` del repositorio `hvla`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un controlador DiT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este modelo con alternativas concretas de la misma categoría (controladores DiT para robótica). La model card no cita modelos de referencia ni comparativas. Los únicos puntos de comparación internos son las variantes del propio repositorio:

| Variante | Parámetros | Paso / filas | Notas |
|---|---|---|---|
| ctrl_85k | ~150M | 85.000 | Modelo base, EMA y raw + optimizador |
| ctrl_ft1 | ~150M | 73.333 | Fine-tune del EMA de 85k |
| ctrl_ft2 | ~150M | 74.500 | Fine-tune sobre índice v3, modelo actual |
| ctrl_v5 (ema/keep 0045704) | 390,5M entrenados | 45.704 / 5.850.112 filas | Final, con DiT de efector final y de ángulos articulares |
| ctrl_v5 (ema/keep 0032000) | 390,5M entrenados | 32.000 / 4.096.000 filas | Anterior a la caída de learning rate, para reanudar |

## Limitaciones y advertencias

- Licencia `other`: no se detallan los términos, por lo que el uso comercial no está confirmado y requiere consultar al autor.
- Los encoders congelados (C-RADIOv4, SigLIP2) y la tabla de texto no se incluyen en el repositorio; es necesario obtenerlos por separado para ejecutar el modelo.
- Los pesos están en formato PyTorch pickle (`.pt`), lo que implica cargar objetos serializados y no ofrece el aislamiento de safetensors.
- El repositorio ocupa 206,2 GB, en gran parte por los ficheros `keep_*` con estado de optimizador; el almacenamiento necesario para descargarlo es elevado.
- El modelo está especializado en control robótico; no es un modelo de lenguaje general y no se documentan capacidades de texto, código o razonamiento.
- No se documentan sesgos, riesgos de alucinación, cobertura lingüística ni límites de contexto; al ser un controlador de acciones, el riesgo principal es la ejecución de trayectorias incorrectas en entornos físicos, que debe mitigarse con supervisión y límites de seguridad.
- El rendimiento reportado en VLABench es de 191/400 (47,75 %) con los checkpoints publicados; el mejor resultado citado (199/400) corresponde a un checkpoint no publicado.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amrit-lal-singh/control.dit
- Repositorio de código `hvla` (referenciado en la model card, sin URL directa): rutas `docs/controller/TODO.md` y `docs/changes/2026-11-18_controller_finetune-ft2-index-v3.md`
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
