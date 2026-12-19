# fjktkm/flowvecfont-cls-l

## Resumen

FVF-CLS/L (FlowVecFont CLS/Large) es un modelo generativo de tipografias vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka. Genera glifos vectoriales condicionados por un identificador de fuente (Font ID) y un identificador de caracter (Character ID), empleando flow matching latente sobre un VAE congelado incluido (FVF-VAE). El modelo resuelve el problema de la generacion automatica de fuentes vectoriales a partir de un conjunto reducido de glifos de referencia, un cuello de botella en el diseno tipografico y en la expansion de familias tipograficas.

Arquitectonicamente es un transformer de 24 capas, ancho 1024, 16 cabezas de atencion y FFN de 4096, con 586M parametros en total (incluyendo el VAE congelado de 14M). Se entrena en 1M pasos sobre Google Fonts fijado en un commit concreto. Su relevancia actual reside en que combina flow matching latente con representacion vectorial de glifos, una aproximacion distinta de los modelos raster (difusion de imagenes) y potencialmente mas util para pipelines de diseno y edicion de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con flow matching latente (24 capas, ancho 1024, 16 cabezas, FFN 4096) + VAE congelado FVF-VAE (14M) |
| Parametros totales | 586M (incluyendo el VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (generacion de glifos vectoriales; el conjunto de caracteres depende del dataset de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | checkpoint Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-CLS/L es un modelo de flow matching latente que opera sobre el espacio latente del VAE FVF-VAE. El transformer (24 capas, ancho 1024, 16 cabezas, FFN 4096) recibe como condiciones un Font ID y un Character ID y genera un latente que el VAE decodifica a contornos vectoriales. El VAE permanece congelado durante el entrenamiento del modelo generativo. El entrenamiento se realizo durante 1M pasos sobre el repositorio de Google Fonts fijado en el commit `47d54ca1ebb14fd864695f1d39dc734f39017c33`.

La innovacion principal es representar glifos como contornos vectoriales en el espacio latente de un VAE, en lugar de rasterizar tipografias, lo que permite generar fuentes escalables y editables directamente. El condicionamiento por Font ID y Character ID permite extender una familia tipografica a nuevos caracteres sin reentrenar por fuente.

## Capacidades

- Generacion de glifos vectoriales a partir de un Font ID y un Character ID.
- Decodificacion de latentes a contornos vectoriales mediante FVF-VAE.
- Condicionamiento por identidad de fuente, lo que permite generar caracteres nuevos de una fuente existente.
- Generacion de fuentes vectoriales escalables (no raster).
- Evaluacion sobre splits de test (SFSC) mediante metricas CD, L1, SSIM, LPIPS, FID y tasa de fallo.
- No se documenta soporte de tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Expansion de familias tipograficas: dado un conjunto de glifos de una fuente, generar los caracteres restantes del repertorio (acentos, simbolos, alfabetos extendidos) condicionando por Font ID y Character ID, reduciendo el trabajo manual de diseno.
- Prototipado rapido de fuentes: los disenadores pueden evaluar la coherencia estilistica de una fuente generando glifos de prueba antes de producir el set completo.
- Localizacion de fuentes: generar glifos para alfabetos adicionales manteniendo el estilo de la fuente original, util en proyectos de localizacion tipografica.
- Pipelines de diseno grafico automatizado: integrar la generacion de glifos vectoriales en herramientas que necesiten glifos coherentes con una fuente dada sin acceso a la fuente completa.
- Investigacion en generacion vectorial: base para experimentos de flow matching latente sobre datos vectoriales, con codigo y configuraciones disponibles en el repositorio.
- Generacion de datasets sinteticos de tipografias: producir glifos vectoriales etiquetados por Font ID y Character ID para entrenar o evaluar otros modelos.
- Edicion y variacion tipografica: explorar variaciones estilisticas condicionadas por el Font ID dentro del espacio latente del VAE.

## Benchmarks y rendimiento

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0136 | 0.0358 | 0.8863 | 0.0685 | 6.51 | 0.74 |

Resultados de generacion en test reportados en el paper. Las definiciones de los splits estan en el README del codigo. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 2.3 GB (checkpoint Lightning `model.ckpt`).
- Parametros: 586M totales (incluyendo VAE de 14M), lo que situa la inferencia en el rango de una GPU consumer de gama alta.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (586M parametros) es compatible con GPU consumer de 8-16 GB en precision reducida.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabria en RTX 4090 o superiores; para entrenamiento o lotes grandes se recomendarian A100/H100, aunque no esta documentado.
- Opciones de despliegue: el flujo oficial usa `uv` y el paquete `flowvecfont` con el comando `flow-cls test` y configuracion `configs/model/large.yaml`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de generacion de fuentes vectoriales en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta condicionado por Font ID y Character ID, por lo que solo puede generar caracteres y fuentes presentes en el vocabulario de entrenamiento (Google Fonts en el commit fijado).
- El conjunto de fuentes de entrenamiento no se redistribuye en el repositorio; el usuario debe obtener Google Fonts por su cuenta para reproducir la evaluacion.
- Tasa de fallo reportada del 0.74 % en el split SFSC: algunos glifos generados pueden ser invalidos o defectuosos.
- No hay informacion sobre sesgos, idiomas soportados ni cobertura de alfabetos fuera del dataset de entrenamiento.
- La licencia MIT cubre los pesos y el codigo, pero el uso de las fuentes de entrenamiento (Google Fonts) esta sujeto a las licencias de cada fuente, no redistribuidas aqui.
- No se documenta cuantizacion, contexto ni soporte de despliegue en frameworks de inferencia estandar, lo que puede complicar la integracion en produccion.
- Riesgo de alucinacion en el sentido de generar contornos vectoriales incoherentes o glifos mal formados para caracteres o fuentes poco representados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-cls-l
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Project page: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- Google Fonts (dataset): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
