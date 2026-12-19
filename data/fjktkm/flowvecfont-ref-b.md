# fjktkm/flowvecfont-ref-b

## Resumen

FVF-REF/B (FlowVecFont Reference B) es un modelo de generacion de fuentes vectoriales desarrollado por fjktkm (Takumu Fujioka y Gouhei Tanaka) que genera el contorno vectorial de un glifo a partir de glifos de referencia de estilo y de caracter. Utiliza una arquitectura de flow matching latente: un transformer de 12 capas y 768 de anchura produce latentes que despues decodifica un VAE congelado (FVF-VAE) en contornos vectoriales. El modelo tiene 144M de parametros en total, incluido el VAE de 14M, y se entreno durante 1M de pasos sobre Google Fonts.

La relevancia de este modelo radica en que aborda la generacion de fuentes vectoriales de forma escalable mediante flow matching en espacio latente, en lugar de generar mapas de bits o trazos de forma autoregresiva. Esto permite condicionar tanto el estilo tipografico (4 glifos de referencia de la fuente objetivo) como el caracter a generar (4 glifos de referencia del caracter objetivo), lo que facilita la extension de fuentes existentes a nuevos glifos manteniendo coherencia estilistica.

El modelo se distribuye con licencia MIT y esta pensado para evaluacion e investigacion en generacion de fuentes vectoriales. El repositorio ocupa 0,6 GB e incluye los pesos en formato de checkpoint de PyTorch Lightning (`model.ckpt`) junto con la integracion del VAE FVF-VAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas, anchura 768, 12 cabezas, FFN 3072, con flow matching latente y VAE decodificador congelado |
| Parametros totales | 144M (incluye 14M del VAE congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en checkpoint de PyTorch Lightning) |
| Idiomas soportados | No disponible (generacion de glifos, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

El modelo se basa en flow matching latente aplicado a la generacion de fuentes vectoriales. Un transformer de 12 capas con anchura 768, 12 cabezas de atencion y FFN de 3072 procesa las condiciones de estilo y de caracter para producir latentes; estos latentes se decodifican a contornos vectoriales mediante el FVF-VAE congelado (14M de parametros). La condicion de estilo se construye con 4 glifos de referencia de la fuente objetivo y la condicion de caracter con 4 glifos de referencia del caracter objetivo.

El entrenamiento se realizo durante 1M de pasos sobre el conjunto de Google Fonts, fijado en el commit `47d54ca1`. El repositorio de codigo no redistribuye las fuentes. No se especifica en la informacion disponible si hubo tecnicas adicionales como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de contornos vectoriales de glifos a partir de glifos de referencia de estilo y de caracter.
- Condicionamiento dual: 4 glifos de referencia de la fuente objetivo y 4 glifos de referencia del caracter objetivo.
- Generacion de fuentes vectoriales escalables, orientada a extension de fuentes existentes a nuevos glifos.
- Salida en formato vectorial (contornos) mediante el decodificador FVF-VAE.
- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni dispone de tool calling, agentes o razonamiento multi-paso.
- No dispone de capacidades multilingues en el sentido de procesamiento de lenguaje natural.

## Casos de uso

- Extension de fuentes tipograficas: dado un conjunto de glifos existentes de una fuente (4 referencias de estilo) y 4 glifos de ejemplo del caracter objetivo, el modelo genera el contorno vectorial del nuevo glifo, permitiendo completar alfabetos incompletos sin disenar cada caracter manualmente.
- Generacion de glifos para alfabetos no latinos: el condicionamiento por caracter permite generar glifos de caracteres concretos a partir de referencias, util para fuentes con cobertura limitada de ciertos alfabetos.
- Prototipado rapido de fuentes: en un flujo de diseno tipografico, el modelo puede producir borradores vectoriales de glifos que el disenador refina posteriormente en herramientas de edicion vectorial.
- Investigacion en generacion de fuentes vectoriales: el modelo sirve como linea base reproducible para comparar metodos de generacion de fuentes (flow matching latente frente a enfoques autoregresivos o basados en mapas de bits).
- Automatizacion de pipelines de fuentes: integrado en el codigo de FlowVecFont, el modelo puede evaluarse sobre splits de test (SFSC, SFUC, UFSC, UFUC) para medir calidad de generacion en entornos de investigacion.
- Generacion de variantes estilisticas: cambiando los 4 glifos de referencia de estilo, el modelo puede producir glifos de un mismo caracter con distintos estilos tipograficos, util para exploracion de diseno.

## Benchmarks y rendimiento

Resultados de evaluacion en los splits de test reportados en el paper:

| Split | CD (↓) | L1 (↓) | SSIM (↑) | LPIPS (↓) | FID (↓) | Fallos (%) (↓) |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0268 | 0.0625 | 0.8219 | 0.1414 | 26.87 | 2.67 |
| SFUC | 0.0264 | 0.0634 | 0.8196 | 0.1428 | 28.22 | 2.66 |
| UFSC | 0.0273 | 0.0661 | 0.8155 | 0.1473 | 32.08 | 3.04 |
| UFUC | 0.0268 | 0.0669 | 0.8128 | 0.1485 | 35.10 | 3.39 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de generacion de fuentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 144M de parametros totales (incluido el VAE de 14M), la inferencia cabe con holgura en GPU de consumo.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano del modelo, cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo (144M de parametros).
- Opciones de despliegue: el flujo oficial usa el repositorio de FlowVecFont con `uv` y la CLI de Hugging Face (`hf download`), ejecutando `uv run flow-ref test` con el checkpoint `model.ckpt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la categoria de generacion de fuentes vectoriales mediante flow matching latente, y no se han publicado comparativas frente a alternativas en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa ni genera texto, por lo que no aplica el uso como chatbot, asistente o generador de codigo.
- Los datos de entrenamiento son Google Fonts en un commit concreto (`47d54ca1`); el modelo puede heredar sesgos de estilo y cobertura de ese conjunto, y las fuentes no se redistribuyen en el repositorio.
- Riesgo de fallos en la generacion: los splits reportan entre un 2,66 % y un 3,39 % de fallos, por lo que en produccion conviene validar los glifos generados.
- La calidad depende de la disponibilidad de 4 glifos de referencia de estilo y 4 del caracter objetivo; con menos referencias o referencias poco representativas el resultado puede degradarse.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las licencias de las fuentes de Google Fonts utilizadas como referencia.
- El modelo se distribuye como checkpoint de PyTorch Lightning, no en formatos estandar de inferencia como GGUF o safetensors, lo que limita su despliegue fuera del codigo oficial de FlowVecFont.
- No se dispone de informacion sobre cuantizacion, longitud de contexto ni idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-ref-b
- Pagina del proyecto: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- VAE FVF-VAE: https://huggingface.co/fjktkm/flowvecfont-vae
- Google Fonts (commit de entrenamiento): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
- Documentacion de uv: https://docs.astral.sh/uv/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
