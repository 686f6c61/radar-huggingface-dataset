# linlianjiang/trace-gs

## Resumen

TRACE-GS es un trabajo de investigacion sobre restauracion de representaciones 3D Gaussian Splatting (3DGS) a partir de vistas dispersas, desarrollado por Linlian Jiang y colaboradores (Yuchen Xi, Sadman Rakib Pinon, Ruigang Yang, Yang Wang y Xinxin Zuo). El repositorio publicado en Hugging Face (`linlianjiang/trace-gs`) no contiene un modelo generativo de lenguaje, sino un checkpoint intermedio de un adaptador LoRA de rango 32 denominado `stage1_lora.safetensors`, entrenado sobre el backbone de difusion de video GSFixer, construido a su vez sobre CogVideoX-5b-I2V.

El objetivo del metodo es la sintesis de vistas novedosas (novel-view synthesis) en escenarios de pocas vistas, donde la reconstruccion 3DGS sufre artefactos por falta de cobertura. TRACE-GS propone un esquema de destilacion de trayectoria on-policy con condicionamiento geometrico privilegiado: primero alinea la direccion del LoRA mediante *Privileged Direction Alignment* (seccion 3.3 de la memoria) y despues clona ese LoRA alineado en un profesor congelado y un estudiante entrenable para la fase de destilacion (seccion 3.4). El checkpoint publicado corresponde solo a la primera fase y, segun la propia model card, no es el estudiante final desplegado en los resultados del articulo.

La relevancia es academica: el repositorio ocupa 0,3 GB, no registra descargas ni likes y se publica bajo licencia "other". Es util para reproducir o continuar el entrenamiento del pipeline, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 32 sobre backbone de difusion de video (GSFixer, basado en CogVideoX-5b-I2V) |
| Parametros totales | no disponible (el repo pesa 0,3 GB; el backbone base CogVideoX-5b-I2V tiene aproximadamente 5.000 millones de parametros, pero el adaptador no declara su recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el contexto equivalente es el numero de vistas de entrada, no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision y video, no textual) |
| Licencia | other (sin terminos detallados en la informacion proporcionada) |
| Formato de pesos | safetensors (`stage1_lora.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32, denotado como phi en la memoria, acoplado a un backbone de difusion de video congelado (GSFixer, construido sobre CogVideoX-5b-I2V). La fase publicada corresponde a *Privileged Direction Alignment*, entrenada con la perdida `L_warm = L_fm^S + L_fm^T + lambda_align * L_align`, que combina perdidas de flow matching sobre renderizados de vistas dispersas (`R_s`) y vistas densas (`R_d`) con un termino de alineacion de direccion. El resultado es una inicializacion compartida desde la que se clonan el profesor congelado (`phi_T`) y el estudiante entrenable (`phi_S`) para la destilacion on-policy de trayectoria.

Los datos de entrenamiento son pares de renderizados de vistas dispersas y densas a lo largo de trayectorias objetivo compartidas, extraidos de escenas de DL3DV y Mip-NeRF 360. La model card indica explicitamente que no se emplearon escenas de NeRFBusters. No se detalla el numero de tokens, pasos de entrenamiento ni si se aplico RLHF/DPO (no aplica en un modelo de vision).

## Capacidades

- Restauracion de representaciones 3D Gaussian Splatting a partir de vistas dispersas.
- Sintesis de vistas novedosas condicionada por renderizados dispersos y densos.
- Alineacion de direccion privilegiada mediante LoRA de rango 32 sobre un backbone de difusion de video.
- Punto de partida para destilacion on-policy de trayectoria (profesor congelado y estudiante entrenable).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No dispone de capacidades multilingues ni de modo de razonamiento (etiquetas think).
- No es un modelo de agentes ni de conversacion multi-turno.

## Casos de uso

- Reproduccion de la fase de Privileged Direction Alignment: cargar `stage1_lora.safetensors` sobre el backbone GSFixer/CogVideoX-5b-I2V congelado y ejecutar el entrenamiento con la perdida `L_warm` para obtener la inicializacion compartida de profesor y estudiante.
- Investigacion en destilacion on-policy para 3DGS: usar el checkpoint como punto de partida para clonar `phi_T` y `phi_S` y continuar con la fase de destilacion de trayectoria descrita en la seccion 3.4.
- Restauracion de reconstrucciones 3DGS con pocas vistas en escenas de interior y exterior de DL3DV y Mip-NeRF 360, donde la cobertura de vistas es insuficiente y se necesita completar la geometria.
- Comparativa de metodos de alineacion geometrica: servir como linea base intermedia para medir el efecto del termino `lambda_align * L_align` frente a entrenamientos sin condicionamiento privilegiado.
- Desarrollo de pipelines de sintesis de vistas novedosas en entornos academicos con acceso a GPU de datacenter, integrando el LoRA en el backbone de difusion de video.
- Estudio de adaptacion de bajo rango (rango 32) sobre modelos de difusion de video de 5.000 millones de parametros, evaluando coste de almacenamiento (0,3 GB) frente a ajuste completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte que este checkpoint es un estado intermedio y no el estudiante final `phi_S` empleado en los resultados del articulo, por lo que no corresponde a las cifras reportadas en arXiv:2608.10286.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el backbone CogVideoX-5b-I2V ronda los 5.000 millones de parametros, lo que en precision bf16 exige del orden de 10-12 GB solo para pesos, mas memoria para activaciones de difusion de video.
- GPU recomendadas: no disponible. Por el tamano del backbone, se espera que requiera GPU de datacenter (A100 40/80 GB, H100) para entrenamiento, y GPU de gama alta (RTX 4090 24 GB o superior) para inferencia con optimizaciones.
- Cabe en consumer GPU: no disponible de forma confirmada; el adaptador LoRA ocupa 0,3 GB, pero el backbone base condiciona el requisito real.
- Opciones de despliegue: no disponible. El formato safetensors es compatible con frameworks de difusion (Diffusers, PyTorch), pero la model card no documenta instrucciones de carga ni servidores de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de restauracion de 3DGS con destilacion on-policy ni cifras de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El checkpoint publicado es un estado intermedio (Privileged Direction Alignment) y no el estudiante final `phi_S` de los resultados del articulo; no debe usarse para reproducir las cifras publicadas.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere consultar el repositorio y el articulo antes de adoptarlo.
- Depende del backbone base `zai-org/CogVideoX-5b-I2V` y de GSFixer; cualquier restriccion de licencia del backbone se hereda.
- Entrenado solo con escenas de DL3DV y Mip-NeRF 360, sin NeRFBusters; el rendimiento en dominios no vistos no esta documentado.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni conversacion.
- No se documentan sesgos, riesgo de alucinacion en el sentido textual, ni limitaciones de contexto o idioma aplicables.
- Repositorio sin descargas ni likes y con fecha de creacion en 2026; no hay evidencia de mantenimiento ni soporte de la comunidad.
- No se especifican requisitos de hardware, cuantizacion ni recuento de parametros del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/linlianjiang/trace-gs
- Pagina del proyecto: https://linlianjiang.github.io/trace-gs/
- arXiv: https://arxiv.org/abs/2608.10286
- Codigo: https://github.com/linlianjiang/trace-gs
- Modelo base: https://huggingface.co/zai-org/CogVideoX-5b-I2V
