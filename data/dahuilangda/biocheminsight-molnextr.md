# dahuilangda/BioChemInsight-MolNexTR

## Resumen

BioChemInsight-MolNexTR es un checkpoint de inferencia derivado del reconocedor MolNexTR, ajustado por el autor dahuilangda para la plataforma BioChemInsight. El modelo resuelve una tarea concreta: el reconocimiento optico de estructuras quimicas (optical chemical structure recognition, OCSR), es decir, convertir recortes de imagenes de diagramas moleculares en una representacion estructurada de atomos, coordenadas y enlaces. No es un modelo de lenguaje general, sino un modelo vision-especifico para quimica.

El checkpoint se publica como un unico fichero PyTorch (`structure-recognition.pth`, 0.4 GB) que contiene los argumentos de inferencia y los tensores del encoder y del decoder, sin estado de optimizador, scheduler ni gradient scaler. La deteccion de paginas de documento, el ensamblaje de estructuras Markush, la extraccion de secuencias y el enlazado de medidas no forman parte de este modelo: los gestiona la aplicacion BioChemInsight.

Es relevante porque ofrece una version reproducible y verificable (con hashes SHA-256 del export y del checkpoint desplegado) de un reconocedor OCSR ajustado sobre diagramas moleculares anotados, incluidos sustituyentes variables. La licencia Apache 2.0 se mantiene desde el modelo upstream MolNexTR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para reconocimiento de estructuras quimicas (MolNexTR); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, no linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MolNexTR, un reconocedor de estructuras quimicas con encoder y decoder que predice identidades de atomos, coordenadas de imagen y enlaces a partir de recortes de diagramas moleculares. El export contiene solo los tensores de inferencia del encoder y del decoder, junto con los argumentos de inferencia; se omiten optimizer, scheduler y gradient scaler.

El ajuste fino se realizo sobre diagramas moleculares anotados, incluidos sustituyentes variables (estructuras Markush). No se dispone de informacion sobre el numero de ejemplos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor verifico los tensores de inferencia contra el checkpoint desplegado y realizo una prueba de humo de reconocimiento en CPU.

## Capacidades

- Reconocimiento optico de estructuras quimicas a partir de recortes de imagen de diagramas moleculares.
- Prediccion de identidades de atomos y sus coordenadas en la imagen.
- Prediccion de enlaces entre atomos.
- Manejo de sustituyentes variables (estructuras Markush) gracias al ajuste fino sobre diagramas anotados.
- Inferencia en CPU verificada mediante prueba de humo.
- No cubre deteccion de paginas de documento, ensamblaje Markush completo, extraccion de secuencias ni enlazado de medidas; esas funciones pertenecen a la aplicacion BioChemInsight.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general ni audio.

## Casos de uso

- Digitalizacion de literatura quimica: convertir figuras de articulos y patentes en estructuras legibles por maquina para construir bases de datos quimicas, usando el modelo sobre recortes de cada diagrama.
- Conversion de imagenes a SMILES u otra representacion estructurada: integrar el checkpoint en un pipeline que traduzca la salida de atomos y enlaces a un formato quimico estandar para busquedas y comparaciones.
- Gestion de patentes con Markush: procesar diagramas con sustituyentes variables, escenario para el que el modelo fue ajustado explicitamente, y derivar las variantes estructurales correspondientes.
- Enriquecimiento de repositorios internos: anadir estructura quimica a documentos escaneados o PDFs de laboratorio, procesando los recortes de diagramas y delegando la segmentacion de pagina a la aplicacion anfitriona.
- Verificacion y control de calidad en publicacion cientifica: comprobar que las estructuras representadas en un manuscrito coinciden con las descritas en el texto, comparando la salida del modelo con la estructura de referencia.
- Analisis de reacciones y rutas sinteticas: extraer reactivos y productos de esquemas de reaccion para alimentar herramientas de retrosintesis o bases de datos de reacciones.
- Despliegue en entornos con recursos limitados: al ser un unico fichero de 0.4 GB con inferencia en CPU verificada, puede ejecutarse en servidores sin GPU para tareas por lotes de digitalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del fichero de pesos es de 0.4 GB, lo que sugiere un modelo compacto.
- GPU recomendadas: no disponibles; no se especifican requisitos de GPU en la model card.
- Cabe en GPU de consumo: probablemente si, dado el tamano del checkpoint, aunque no se confirma en la informacion.
- Opciones de despliegue: inferencia mediante PyTorch con el codigo del repositorio BioChemInsight; el autor realizo una prueba de humo en CPU. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioChemInsight-MolNexTR | no disponible | no aplica | OCSR (imagen a estructura) | Apache 2.0 | Hugging Face (checkpoint de inferencia) |
| MolNexTR (upstream) | no disponible | no aplica | OCSR | Apache 2.0 | GitHub y pesos en Hugging Face |
| Otros reconocedores OCSR | no disponible | no disponible | OCSR | no disponible | no disponible |

La comparativa se limita al modelo upstream del que deriva; no se dispone de datos de rendimiento ni de otros reconocedores OCSR en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: solo reconoce estructuras quimicas a partir de recortes de imagen; no realiza deteccion de pagina, ensamblaje Markush completo, extraccion de secuencias ni enlazado de medidas.
- Sin datos de rendimiento: no hay benchmarks publicados que permitan estimar la precision en produccion.
- Riesgo de error en diagramas complejos: al ser un reconocedor de imagenes, puede fallar en diagramas con ruido, baja resolucion o notacion no vista durante el ajuste.
- Sesgos: no se documentan sesgos, pero el ajuste fino sobre un conjunto anotado concreto puede limitar la generalizacion a otros estilos de dibujo.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribucion (NOTICE) y la licencia del modelo upstream.
- Reproducibilidad: el export omite estado de entrenamiento; solo sirve para inferencia, no para continuar el ajuste fino.
- Idiomas: no aplica, aunque la calidad del reconocimiento puede depender de la convencion de dibujo quimico utilizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dahuilangda/BioChemInsight-MolNexTR
- Repositorio BioChemInsight: https://github.com/dahuilangda/BioChemInsight
- Plataforma BioChemInsight: https://www.biocheminsight.top/
- MolNexTR upstream (GitHub): https://github.com/CYF2000127/MolNexTR
- Pesos upstream MolNexTR: https://huggingface.co/datasets/CYF200127/MolNexTR
