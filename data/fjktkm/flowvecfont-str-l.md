# fjktkm/flowvecfont-str-l

## Resumen

FVF-STR/L es un modelo de generacion de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka (repositorio fjktkm), presentado en el articulo FlowVecFont: Scalable Vector Font Generation via Latent Flow Matching. Se trata de un modelo de flow matching latente que genera un glifo en el estilo de unos glifos de referencia, condicionado por el identificador del caracter. Los latentes generados se decodifican a contornos vectoriales mediante el VAE incluido, FVF-VAE.

El modelo tiene 582 millones de parametros, incluyendo el VAE congelado de 14 millones, y emplea un transformer de 24 capas con anchura 1024, 16 cabezas y FFN de 4096. La condicion de estilo se construye con 4 glifos de referencia de la fuente objetivo, y la condicion de caracter con su ID. Se entreno durante 1 millon de pasos sobre Google Fonts.

Su relevancia radica en abordar la generacion de fuentes vectoriales de forma escalable mediante flow matching latente, un enfoque alternativo a los modelos autorregresivos de contornos o a los enfoques de difusion sobre puntos. La licencia MIT y la disponibilidad del codigo, el VAE y los pesos lo hacen directamente evaluable en tareas de diseno tipografico automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching latente (24 capas, anchura 1024, 16 cabezas, FFN 4096) con VAE decodificador congelado (FVF-VAE) |
| Parametros totales | 582M (incluye el VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de glifos, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (.ckpt) |

## Arquitectura y entrenamiento

FVF-STR/L es un modelo de flow matching en espacio latente. El transformer, de 24 capas con anchura 1024, 16 cabezas de atencion y FFN de 4096, opera sobre representaciones latentes de glifos y se condiciona por dos vias: el ID del caracter a generar y un conjunto de 4 glifos de referencia que definen el estilo de la fuente objetivo. Los latentes resultantes se decodifican a contornos vectoriales con FVF-VAE, un VAE congelado de 14 millones de parametros que se distribuye por separado en el repositorio fjktkm/flowvecfont-vae.

El entrenamiento se realizo durante 1 millon de pasos sobre el conjunto de Google Fonts fijado en el commit 47d54ca1, que el repositorio de codigo incluye como submódulo. No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un modelo de generacion de glifos estos mecanismos no son el esquema habitual. La innovacion principal es el uso de flow matching latente para generar contornos vectoriales completos en lugar de predecir puntos o comandos de forma autorregresiva.

## Capacidades

- Generacion de glifos vectoriales en el estilo de una fuente de referencia a partir de 4 glifos de ejemplo y del ID del caracter.
- Decodificacion de latentes a contornos vectoriales mediante el VAE FVF-VAE incluido en el ecosistema del proyecto.
- Condicionamiento de estilo por referencia: permite transferir el estilo tipografico de una fuente a caracteres no presentes en la referencia.
- Evaluacion reproducible sobre los splits de test SFSC y UFSC definidos en el repositorio de codigo.
- Integracion con el ecosistema TorchFont para manipulacion de fuentes vectoriales.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; el modelo no es un modelo de lenguaje.

## Casos de uso

- Completado de fuentes incompletas: dado un conjunto de 4 glifos de referencia de una fuente en desarrollo, el modelo genera los glifos restantes del repertorio en el mismo estilo, reduciendo el trabajo manual de diseno tipografico.
- Creacion rapida de variantes estilisticas: a partir de una fuente base, se pueden generar versiones con el estilo de otra fuente de referencia para explorar alternativas de diseno antes de la produccion.
- Generacion de fuentes para prototipado de interfaces: permite obtener glifos vectoriales coherentes para maquetas y pruebas de concepto sin depender de fuentes comerciales.
- Localizacion de fuentes a nuevos alfabetos: el condicionamiento por ID de caracter permite generar glifos de caracteres adicionales manteniendo el estilo de la fuente original.
- Investigacion en generacion vectorial: el modelo sirve como linea base reproducible (codigo, VAE y pesos bajo MIT) para comparar metodos de flow matching frente a difusion o modelos autorregresivos en generacion de glifos.
- Automatizacion de pipelines de diseno tipografico: integrado via TorchFont, puede insertarse en flujos que necesiten generar o completar glifos de forma programatica, por ejemplo en la creacion de familias tipograficas a medida.

## Benchmarks y rendimiento

Resultados de evaluacion reportados en el articulo sobre los splits de test SFSC y UFSC:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0209 | 0.0479 | 0.8528 | 0.1016 | 11.53 | 1.43 |
| UFSC | 0.0217 | 0.0511 | 0.8458 | 0.1066 | 11.68 | 1.89 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- El repositorio de pesos ocupa 2,3 GB, lo que corresponde a un checkpoint en precision de 16 bits o similar para los 582M de parametros; el VAE se descarga por separado.
- No se dispone de estimaciones de VRAM para inferencia en la informacion proporcionada; como referencia orientativa, un modelo de 582M en fp16 requiere del orden de 1,2 GB solo para pesos, mas el estado de inferencia y el decodificador VAE.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo; por tamano, es plausible que quepa en GPU de consumo con 8-16 GB, pero no hay datos confirmados.
- Opciones de despliegue: el flujo oficial usa el repositorio de codigo con uv y un checkpoint de PyTorch Lightning (`model.ckpt`) ejecutado con el comando `flow-style-ref test`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de generacion de fuentes vectoriales (parametros, contexto, rendimiento o licencia) para establecer una comparativa cuantitativa. El articulo asociado (arXiv:2611.32327) es la referencia indicada para comparaciones con trabajos previos.

## Limitaciones y advertencias

- El modelo genera glifos condicionados por el ID de caracter; no es un modelo de lenguaje y no procesa texto ni conversaciones.
- No se dispone de informacion sobre sesgos, cobertura de alfabetos o caracteres fuera del conjunto de entrenamiento (Google Fonts).
- Riesgo de fallos de generacion: la tasa de fallos reportada es del 1,43 % en SFSC y del 1,89 % en UFSC, por lo que en produccion conviene validar los glifos generados.
- La calidad depende de los 4 glifos de referencia; referencias pobres o atipicas pueden degradar el estilo generado.
- Los datos de entrenamiento (Google Fonts) no se redistribuyen con el modelo; el uso comercial debe verificar las licencias de las fuentes de origen empleadas.
- La licencia del modelo es MIT, pero no se detallan restricciones adicionales sobre los glifos generados.
- No hay informacion sobre cuantizacion ni sobre despliegue en entornos de produccion de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjktkm/flowvecfont-str-l
- VAE decodificador FVF-VAE: https://huggingface.co/fjktkm/flowvecfont-vae
- Pagina del proyecto: https://flowvecfont.fjktkm.com/
- Articulo en arXiv: https://arxiv.org/abs/2611.32327
- Repositorio de codigo: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- Google Fonts (datos de entrenamiento, commit 47d54ca1): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
