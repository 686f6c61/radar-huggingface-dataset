# heyleydotdev/bedub-sinhala-nipunika

## Resumen

Bedub Sinhala — Nipunika es un modelo de sintesis de voz (text-to-speech) en cingales, exportado a ONNX a partir del modelo original SinhalaVITS-TTS-F1 desarrollado por Dialog Axiata PLC y el Dialog–UoM Research Lab. Lo publica el usuario heyleydotdev como parte de la aplicacion de escritorio Bedub, con el objetivo de que la sintesis pueda ejecutarse localmente sin depender de Python ni de un entorno de inferencia PyTorch.

El modelo emplea la arquitectura VITS, un sistema end-to-end de TTS que combina un codificador de texto, un predictor estocastico de duraciones, un flujo normalizador y un decodificador HiFi-GAN, todo entrenado de forma adversarial con perdidas de reconstruccion. El grafo exportado ocupa 113.883.168 bytes en fp32 (opset 17) y expone como entradas los ids de texto, las longitudes de texto, las tres escalas de inferencia y las dos fuentes de ruido (predictor de duraciones y codificador de texto), de modo que la misma semilla de ruido produce el mismo audio en PyTorch y en ONNX.

Su relevancia es practica: permite integrar sintesis en cingales en aplicaciones de escritorio nativas con runtime ONNX, sin GPU ni stack de Python, manteniendo paridad numerica verificada con el modelo original (correlacion de Pearson de 1.000000 en log-mel sobre una frase fija de prueba). Es un modelo de un solo idioma y un solo hablante, orientado a despliegue ligero mas que a investigacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS: codificador de texto, predictor estocastico de duraciones, flujo normalizador, decodificador HiFi-GAN) |
| Parametros totales | no disponible (grafo ONNX de 113.883.168 bytes en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (exportacion en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | cingales (si) |
| Licencia | MPL-2.0 |
| Formato de pesos | ONNX (opset 17, fp32) y JSON de configuracion |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de sintesis end-to-end que modela la duracion de los fonemas de forma estocastica y aprende la distribucion acustica mediante un flujo normalizador condicionado por el texto. La salida se genera con un decodificador de tipo HiFi-GAN y el entrenamiento combina perdidas adversariales, de reconstruccion espectral y de alineamiento monotonico. El grafo ONNX exportado incluye explicitamente las dos fuentes de aleatoriedad (ruido del predictor de duraciones y ruido del codificador de texto), lo que permite reproducibilidad exacta entre PyTorch y ONNX.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el numero de tokens ni sobre si se aplicaron tecnicas de RLHF o ajuste fino preferencial; la model card solo documenta la procedencia (Dialog Axiata PLC y Dialog–UoM Research Lab) y el proceso de exportacion. La innovacion destacable de esta publicacion es la exportacion a ONNX con paridad numerica verificada (Pearson 1.000000 en log-mel sobre una frase fija) y validacion por escucha, pensada para ejecucion local en la aplicacion Bedub sin Python.

## Capacidades

- Sintesis de voz en cingales a partir de texto de entrada.
- Generacion de audio determinista dada una semilla de ruido fija, con paridad entre PyTorch y ONNX.
- Control de las tres escalas de inferencia habituales en VITS (duracion, ruido y ruido de duracion), lo que permite ajustar velocidad y variabilidad.
- Ejecucion local en runtime ONNX sin dependencias de Python ni de PyTorch.
- Un unico hablante (voz Nipunika); no se documenta soporte multi-hablante.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision; es exclusivamente un modelo de TTS.
- No se documenta soporte multilingue mas alla del cingales.

## Casos de uso

- Lectura de contenido en cingales en aplicaciones de escritorio: el modelo se integra via ONNX Runtime en la app Bedub para leer articulos, notificaciones o mensajes sin conexion, aprovechando que el grafo es autonomo y no requiere Python.
- Accesibilidad para personas con discapacidad visual: sintesis local de textos en cingales en lectores de pantalla o herramientas de asistencia, con latencia baja al no depender de servicios en la nube.
- Asistentes de voz offline: generacion de respuestas habladas en cingales en asistentes de escritorio o dispositivos sin conectividad, usando la semilla de ruido para reproducir respuestas consistentes.
- Aplicaciones educativas de aprendizaje de idiomas: reproduccion de frases y vocabulario en cingales con velocidad ajustable mediante la escala de duracion del modelo.
- Sistemas de megafonia o avisos automatizados: generacion previa de locuciones en cingales para transporte, comercio o administracion, con control de velocidad y entonacion mediante las escalas de inferencia.
- Prototipado de interfaces conversacionales: integracion en pipelines de TTS para demos y pruebas de usuario en cingales, al poder desplegarse en CPU con un runtime ONNX ligero.
- Investigacion en TTS de bajos recursos: uso como linea base reproducible para experimentos de sintesis en cingales, gracias a la paridad numerica documentada entre PyTorch y ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la verificacion de paridad entre PyTorch y ONNX sobre una frase fija de prueba (correlacion de Pearson en log-mel de 1.000000), junto con validacion por escucha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el grafo ONNX en fp32 ocupa aproximadamente 114 MB, por lo que la inferencia en CPU es viable y el uso de memoria es reducido.
- GPU recomendadas: no se especifican; al ser un modelo pequeno de TTS, cualquier GPU moderna es suficiente, y la ejecucion en CPU con ONNX Runtime es el escenario previsto por la aplicacion Bedub.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo, aunque el diseno apunta a ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (escenario documentado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Bedub Sinhala — Nipunika (este modelo) | no disponible (grafo ONNX de ~114 MB fp32) | no aplica (TTS por frase) | cingales | MPL-2.0 | ONNX | Hugging Face |
| dialoglk/SinhalaVITS-TTS-F1 (modelo base) | no disponible | no aplica | cingales | no disponible en la informacion | PyTorch (formato no detallado) | Hugging Face |
| Alternativas VITS multilingues | no disponible | no aplica | varios | variable | PyTorch/ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma (cingales) y un unico hablante; no cubre otros idiomas ni voces.
- Al ser un modelo de sintesis, puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento, asi como artefactos acusticos en frases muy largas o con caracteres especiales.
- No se documentan sesgos especificos, pero al derivar de un corpus de Dialog Axiata PLC y Dialog–UoM Research Lab puede reflejar las caracteristicas del dominio y registro de dicho corpus.
- La licencia MPL-2.0 permite uso comercial, pero obliga a publicar las modificaciones del codigo cubierto y a mantener los avisos de licencia; conviene revisar las obligaciones de distribucion en forma ejecutable.
- El modelo base original (dialoglk/SinhalaVITS-TTS-F1) tiene su propia licencia, no detallada en la informacion disponible; la exportacion hereda MPL-2.0 segun el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No se documentan cuantizaciones alternativas ni soporte para otros runtimes distintos de ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyleydotdev/bedub-sinhala-nipunika
- Modelo base: https://huggingface.co/dialoglk/SinhalaVITS-TTS-F1
- Revision del modelo base citada: 0a695a76ebcdb8b0cfb73e49b37814e67d1e893c
- Licencia MPL-2.0: https://www.mozilla.org/en-US/MPL/2.0/
