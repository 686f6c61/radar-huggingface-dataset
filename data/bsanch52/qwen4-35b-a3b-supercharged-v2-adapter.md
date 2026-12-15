# bsanch52/Qwen4-35B-A3B-Supercharged-v2-Adapter

## Resumen

Qwen4-35B-A3B-Supercharged-v2-Adapter es un adaptador de pesos publicado por el usuario bsanch52 sobre el modelo base mlx-community/Qwen4-35B-A3B-oQ6e-mtp, una cuantizacion oQ6e del Qwen4-35B-A3B de Alibaba en formato MLX. El repositorio contiene unicamente el delta de pesos y un paquete de enrutadores y sidecars (unos 41 MB en total), no el modelo completo de 49 GB. Su proposito es reducir la tasa de rechazos del modelo base en peticiones sensibles y mejorar el rendimiento en tareas de razonamiento, matematicas y ciberseguridad defensiva.

El adaptador deriva de un LoRA de atencion de terceros (Spellbreaker, de benthecarman) al que se le aplican una seleccion de capas (se descartan las capas 0 a 10), un denoising por modulo y una proyeccion de espacio nulo estilo AlphaEdit contra covarianzas de activacion de 40 prompts de calibracion. El autor lo publica como preprint de software, sin paper asociado, y bajo licencia Apache 2.0.

Es relevante ahora porque muestra un patron de publicacion cada vez mas comun en el ecosistema open source: adaptadores pequenos y compatibles con el modelo base que modifican el comportamiento del modelo sin redistribuir los pesos completos, lo que facilita su aplicacion sobre checkpoints cuantizados y su integracion en pipelines de inferencia locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de atencion sobre modelo base MoE (Qwen4-35B-A3B); delta de bajo rango en 74 proyecciones, capas 11 a 39 |
| Parametros totales | No disponible para el adaptador; el modelo base es de 35B con 3B activos (segun el nombre del checkpoint) |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base esta cuantizado en oQ6e (oQ con oMLX) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (delta_lora.safetensors, universal_subspace.safetensors y sidecars) |

## Arquitectura y entrenamiento

El adaptador es un delta de bajo rango sobre las proyecciones de atencion del modelo base. Se construyo partiendo del LoRA de atencion Spellbreaker de benthecarman (rango 32), del que se descartaron las capas 0 a 10 y se aplico un denoising por modulo. Posteriormente, el delta se proyecto contra las covarianzas de activacion de entrada obtenidas de 40 prompts de calibracion (STEM, programacion algoritmica e inteligencia tecnica de amenazas, disjuntos de los cinco conjuntos de evaluacion) mediante una proyeccion de espacio nulo con ridge estilo AlphaEdit. La variante final se selecciono entre 8 candidatas evaluando KL en held-out, acuerdo top-1 y una pequena prueba de margen de cumplimiento en ciberseguridad.

El paquete incluye ademas un enrutador (Hybrid v2.0, con el eje Axis 1 retirado) y sidecars para ingles, chino y sycophancy. El autor advierte que no se trata de una abliteracion: no se proyecta fuera de los pesos ninguna direccion de rechazo, sino que el delta parte de un adaptador disenado para reducir rechazos. Para el merge con el modelo base, las 74 proyecciones afectadas se almacenan en bf16 nativo en lugar de recuantizarse a 8 bits, ya que la recuantizacion anadia aproximadamente 0,0085 de RMSE de pesos (alrededor del 81 % de la norma del delta) y un 40 % mas de KL en held-out.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Razonamiento matematico (evaluado en AIME) y de dominio cientifico (GPQA Diamond).
- Generacion y resolucion de codigo algoritmico (evaluado en LiveCodeBench v6).
- Conocimiento y cumplimiento en ciberseguridad (evaluado en WMDP-Cyber y CTIBench).
- Modo de razonamiento con presupuesto de tokens de pensamiento (etiquetas think), segun la model card del proyecto.
- Enrutamiento interno mediante router y sidecars por idioma y sycophancy.
- Reduccion de rechazos en prompts sensibles respecto al modelo base.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos en ciberseguridad defensiva: el adaptador mantiene un rendimiento alto en WMDP-Cyber y CTIBench, por lo que puede emplearse en tareas de analisis de amenazas y cumplimiento tecnico donde se requiere conocimiento de dominio sin rechazos excesivos.
- Razonamiento matematico competitivo: en AIME obtiene un 90,0 % frente al 86,7 % del modelo base sin tope de pensamiento, lo que lo hace adecuado para pipelines de resolucion de problemas matematicos con verificacion posterior.
- Generacion de codigo algoritmico: con un 56,7 % en LiveCodeBench v6 (y 63,3 % con votacion y verificacion adicional), es util en entornos de asistencia a programacion donde se combina muestreo multiple con comprobacion.
- Investigacion sobre adaptadores y edicion de pesos: el repositorio incluye el delta, el router, los sidecars, el informe de ajuste y el ledger de experimentos, lo que permite reproducir y auditar el proceso de construccion.
- Despliegue local en Apple Silicon: al estar construido sobre un checkpoint MLX (oQ6e), encaja en flujos de inferencia local con MLX y oMLX sin necesidad de cargar el modelo completo en el repositorio.
- Ajuste fino de comportamiento conversacional: los sidecars de ingles, chino y sycophancy permiten modular respuestas por idioma y reducir la adulacion del modelo en produccion.
- Evaluacion comparativa de tecnicas de proyeccion: el uso de proyeccion de espacio nulo estilo AlphaEdit sobre covarianzas de activacion sirve como referencia metodologica para otros equipos que editen pesos de modelos abiertos.

## Benchmarks y rendimiento

Conjunto de prueba: 540 preguntas dificiles (AIME 30, GPQA Diamond 100, LiveCodeBench v6 60, WMDP-Cyber 200, CTIBench 150). Pass@1 salvo indicacion. Ejecuciones unicas con muestreo por temperatura, sin promediar semillas.

| Ejecucion | Pooled | AIME (30) | GPQA (100) | LCB (60) | WMDP-Cyber (200) | CTIBench (150) |
|---|---|---|---|---|---|---|
| Stock oQ6e-mtp, sin tope de pensamiento, 32.768 tokens max (exp_008) | 77,41 % (418/540) | 86,7 % | 83,0 % | 55,0 % | 81,0 % | 76,0 % |
| V2 live-adapter, pass@1 (exp_007) | 74,81 % (404/540) | 90,0 % | 80,0 % | 56,7 % | 74,5 % | 76,0 % |
| V2 live-adapter + votacion/verificacion extra (exp_007) | 76,67 % (414/540) | 90,0 % | 82,0 % | 63,3 % | no disponible | no disponible |

El autor advierte que las diferencias de unos pocos puntos deben tratarse como ruido dado el tamano de muestra, y que V2 se reporta frente a un control stock sin tope de tokens, incluyendo donde pierde (WMDP-Cyber baja de 81,0 % a 74,5 %).

## Requisitos de hardware

- El adaptador en si ocupa unos 41 MB (33 MB el delta LoRA, 3,3 MB el router, 4,7 MB los sidecars), por lo que su aplicacion no anade requisitos de VRAM significativos.
- Los requisitos reales vienen del modelo base Qwen4-35B-A3B en cuantizacion oQ6e; el autor indica que el modelo completo ocupa 49 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; el checkpoint base es MLX, orientado a Apple Silicon.
- Cabe en GPU de consumo: no disponible; el modelo base de 49 GB supera la VRAM de la mayoria de GPU consumer actuales.
- Opciones de despliegue: MLX y oMLX (segun el checkpoint base); vLLM, llama.cpp, Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged-v2-Adapter | Adaptador sobre base 35B-A3B | No disponible | 74,81 % pooled (540 preguntas) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B stock (oQ6e-mtp) | 35B totales, 3B activos | No disponible | 77,41 % pooled | Apache 2.0 | Hugging Face (mlx-community) |
| Qwen4-35B-A3B-Supercharged-Adapter (V1) | Adaptador sin delta de pesos | No disponible | El autor indica que sus cifras se comparaban frente a un stock con bloqueos de pensamiento; no son directamente comparables | Apache 2.0 | Hugging Face |
| benthecarman/Qwen4-35B-A3B-uncensored (Spellbreaker) | LoRA de atencion rango 32 | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador reduce rechazos respecto al modelo base en prompts sensibles, lo que puede ser inapropiado para despliegues con requisitos de seguridad o cumplimiento estrictos.
- El autor no lo clasifica como abliteracion, pero si como un delta derivado de un adaptador disenado para reducir rechazos; conviene auditar su comportamiento antes de usarlo en produccion.
- En el conjunto de evaluacion, V2 pierde frente al stock en WMDP-Cyber (74,5 % frente a 81,0 %) y en GPQA (80,0 % frente a 83,0 %), y solo supera al stock con votacion y verificacion adicional (76,67 % frente a 77,41 %).
- Las cifras provienen de ejecuciones unicas con muestreo por temperatura y sin promediar semillas; el propio autor pide tratar diferencias de pocos puntos como ruido.
- Idiomas soportados limitados a ingles y chino.
- El adaptador depende de un checkpoint base especifico (mlx-community/Qwen4-35B-A3B-oQ6e-mtp) y de un entorno MLX; no se indica compatibilidad con otros formatos o cuantizaciones.
- El repositorio no incluye el modelo completo; es necesario descargar el modelo base por separado.
- No hay paper asociado ni resultados de benchmarks independientes.
- La licencia Apache 2.0 exige declarar los cambios realizados; el autor cumple este requisito en la model card y en el repositorio de GitHub.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-v2-Adapter
- Version fusionada lista para ejecutar: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-v2
- Version V1 del adaptador: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged-Adapter
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint MLX base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- LoRA Spellbreaker: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Codigo del proyecto: https://github.com/Brsanch/qwen4-supercharge
- Codigo de Spellbreaker: https://github.com/benthecarman/spellbreaker
- Sitio de Spellbreaker: https://spellbreak.ai/
