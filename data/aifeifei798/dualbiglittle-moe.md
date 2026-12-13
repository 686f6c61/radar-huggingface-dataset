# aifeifei798/DualBigLittle-MoE

## Resumen

DualBigLittle-MoE es una arquitectura de mezcla de expertos (MoE) jerarquica de tres niveles desarrollada por el usuario aifeifei798, publicada bajo licencia Apache 2.0. Su objetivo es resolver dos problemas clasicos de los MoE convencionales: la degradacion del rendimiento en dominios STEM (codigo, matematicas, logica simbolica) frente a las tareas de lenguaje natural, y el elevado coste de VRAM que impide desplegar estos modelos en hardware de consumo. La propuesta se inspira en las arquitecturas de CPU moviles de tres clusters (ultra-cores, performance-cores y efficiency-cores).

El modelo parte de una base Qwen y anade dos nucleos densos residentes en VRAM (uno congelado para lenguaje y otro especializado en STEM mediante ajuste contrastivo con tasa de aprendizaje de 2e-5) mas un pool de 896 micro-expertos en forma de adaptadores LoRA de rango 16 (unos 64 KB cada uno) almacenados en RAM del host y transmitidos por PCIe bajo demanda. El resultado declarado es un incremento de solo unos 560 MB de VRAM adicional para 28 capas de nucleos STEM y 896 micro-expertos.

La relevancia del proyecto es fundamentalmente de sistemas e inferencia: demuestra que es posible anadir capacidad especializada a un modelo denso sin multiplicar los requisitos de memoria, manteniendo un throughput de 17 a 22 tokens por segundo en hardware de consumo. El repositorio ocupa 0,6 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE jerarquica de tres niveles sobre base densa Qwen (transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (Top-8 micro-expertos por token y capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (libreria pytorch); no se detalla safetensors ni GGUF |

## Arquitectura y entrenamiento

La topologia se organiza en tres niveles. El nivel 1 es el MLP denso original del modelo Qwen, congelado al 100 % y fijado en VRAM, que actua como ancla de lenguaje y sintaxis. El nivel 2 es un nucleo denso gemelo clonado del anterior y ajustado de forma contrastiva con baja temperatura (tasa de aprendizaje 2e-5) para tareas de sintesis de codigo, derivaciones algebraicas y logica dura; tambien reside en VRAM, por lo que no introduce latencia PCIe. La fusion de ambos se realiza dentro de la VRAM mediante una combinacion ponderada que produce la salida densa de base.

El nivel 3 es un pool de 896 micro-expertos LoRA de rango 16 (unos 64 KB cada uno, 56 MB en total) almacenados en RAM fijada del host y transmitidos asincronamente por DMA sobre PCIe mediante streams CUDA no bloqueantes. Un micro-router selecciona los 8 mejores especialistas por token, lo que supone 224 transferencias dinamicas por token (28 capas x 8). La salida final combina la base densa con la contribucion de los micro-expertos ponderada por un factor de 0,3. Un controlador de enrutamiento macro puntua la intencion semantica del token y reparte el peso entre el nucleo de artes y el de ciencias. El autor declara una separacion de dominio del 98,0 % hacia el nucleo STEM en algoritmos Python y del 78,8 % hacia el nucleo de artes en prosa literaria.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento especializado en STEM: algoritmos, demostraciones matematicas y logica simbolica mediante el nucleo denso dedicado.
- Sintesis de codigo, con micro-expertos especificos para codigo (indices 00 a 07), matematicas (08 a 15) y escritura (16 a 31).
- Fluidez de lenguaje natural y razonamiento de sentido comun preservados por el nucleo congelado.
- Enrutamiento dinamico por token entre dominios de artes y ciencias.
- Inferencia en hardware de consumo mediante streaming de expertos desde RAM del host.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Asistencia de programacion en estaciones de trabajo locales: el nucleo STEM y los micro-expertos de codigo permiten generar y revisar algoritmos en Python sin salir de una GPU de gama de entrada, con un throughput declarado de 17 a 22 tokens por segundo.
- Tutoria de matematicas y resolucion de problemas algebraicos: el nucleo denso ajustado de forma contrastiva esta disenado especificamente para derivaciones paso a paso, manteniendo la explicacion en lenguaje natural gracias al nucleo de artes.
- Generacion de documentacion tecnica bilingue: al soportar ingles y chino, puede redactar y traducir documentacion de API o manuales tecnicos en ambos idiomas.
- Prototipado de sistemas MoE en investigacion: la implementacion de enrutamiento jerarquico y streaming PCIe sirve como banco de pruebas para estudiar el equilibrio entre capacidad, latencia y memoria en arquitecturas de expertos.
- Despliegue en entornos de borde o estaciones sin GPU de datacenter: el diseno mantiene el consumo de VRAM bajo (unos 560 MB adicionales sobre la base), lo que lo hace apto para equipos con GPUs de gama de entrada.
- Redaccion creativa y copywriting: el nucleo de artes congelado garantiza que la calidad de prosa y sintaxis no se degrade tras anadir los expertos especializados.
- Educacion y demostraciones de arquitecturas de inferencia eficiente: util para cursos o articulos que expliquen el particionado de memoria entre VRAM y RAM del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor unicamente reporta metricas internas de sistema:

| Metrica | Valor declarado |
|---|---|
| Separacion de dominio hacia nucleo STEM (algoritmos Python) | 98,0 % |
| Separacion de dominio hacia nucleo de artes (prosa) | 78,8 % |
| VRAM adicional para 28 capas STEM y 896 micro-expertos | ~560 MB |
| Throughput en hardware de consumo | 17,0 - 22,0 tokens/s |
| Transferencias dinamicas por token | 224 (28 capas x 8 expertos) |
| Tamano de cada micro-experto LoRA | ~64 KB (rango 16) |
| Tamano total del pool de micro-expertos | 56 MB |

## Requisitos de hardware

- VRAM estimada: no disponible en cifras absolutas; el autor indica que la ampliacion respecto al modelo base supone unos 560 MB adicionales, por lo que el requisito total depende del Qwen base empleado.
- GPU recomendadas: no se especifican modelos concretos; el diseno apunta a GPUs de gama de entrada y estaciones de trabajo con suficiente RAM del host y PCIe con soporte de DMA.
- Cabe en GPU de consumo: si, segun el autor, gracias al bajo incremento de VRAM; no se detalla que modelos exactos.
- Almacenamiento en RAM del host: al menos 56 MB para el pool de micro-expertos en memoria fijada, mas el espacio del runtime.
- Opciones de despliegue: implementacion propia en PyTorch 2.0 o superior con streams CUDA; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17 a 22 tokens por segundo en hardware de consumo segun el autor; la latencia por token depende del ancho de banda PCIe por las 224 transferencias dinamicas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos MoE ni datos de benchmarks que permitan una comparacion rigurosa con alternativas como Mixtral, Qwen-MoE u otros. La unica referencia es que la base densa procede de la familia Qwen, sin especificar la variante ni el tamano.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia independiente de calidad en MMLU, HumanEval, GSM8K ni otras tareas estandar.
- El repositorio no registra descargas ni valoraciones, y el proyecto parece muy reciente; no hay validacion de la comunidad.
- Solo soporta ingles y chino; no se declara soporte de castellano.
- La longitud de contexto, el numero de parametros y las opciones de cuantizacion no estan documentados, lo que dificulta planificar el despliegue.
- El rendimiento depende criticamente del ancho de banda PCIe y de la RAM del host: 224 transferencias por token pueden degradarse en placas con PCIe limitado.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines de automatizacion que dependan de function calling sin trabajo adicional.
- Riesgo de alucinacion no evaluado; al ser un modelo especializado por enrutamiento, los errores de clasificacion del router pueden dirigir tokens al nucleo equivocado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo Qwen base empleado, ya que sus terminos pueden imponer restricciones adicionales.
- La implementacion es propia en PyTorch y no se integra con frameworks de inferencia estandar, lo que incrementa el coste de mantenimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aifeifei798/DualBigLittle-MoE
- Repositorio GitHub: https://github.com/aifeifei798/DualBigLittle-MoE
- DOI: https://doi.org/10.57967/hf/10650
- PyTorch: https://pytorch.org/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
