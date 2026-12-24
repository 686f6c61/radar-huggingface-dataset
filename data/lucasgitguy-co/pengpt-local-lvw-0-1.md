# Lucasgitguy-co/PenGPT-local-LvW-0.1

## Resumen

PenGPT Local LvW 0.1 es un modelo de generacion de escritura manuscrita en forma de trazos de boligrafo (pen strokes vectoriales), desarrollado por Lucasgitguy-co como fine-tuning del modelo PenGPT de Sam Greydanus. Con 6.077.568 parametros, el modelo genera texto escrito a mano en neerlandes e ingles reproduciendo el estilo caligrafico concreto del autor, entrenado a partir de 75 palabras y pares de letras trazados desde una unica pagina fotografiada.

El problema que resuelve es la personalizacion del estilo de escritura cuando el estilo del autor se aleja de la media (por ejemplo, una "l" que se escribe como una "L" pequena o una "f" como una "F" con barra), casos en los que el modelo base PenGPT-Local, que copia un estilo sin entrenamiento, falla. La relevancia actual radica en que se distribuye en multiples formatos (numpy npz, safetensors, GGUF, PyTorch, ONNX, OpenVINO y MLX) y puede ejecutarse completamente offline en hardware de consumo, incluso en un Apple M4 o para controlar un plotter de boligrafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de generacion secuencial de trazos (pen strokes); estructura concreta no disponible |
| Parametros totales | 6.077.568 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No incluye copias de 8 bits (se descartaron por desviacion de trazo respecto al original); pesos en f32 en GGUF |
| Idiomas soportados | neerlandes (nl), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | npz (numpy), safetensors, GGUF, PyTorch (.pt), ONNX, OpenVINO, MLX |

## Arquitectura y entrenamiento

El modelo es el componente de "mano" (hand model) de PenGPT, una red generativa de trazos de boligrafo en lugar de pixeles, lo que permite salidas vectoriales escalables (SVG) y ficheros G-code para plotters. Se partio de los pesos de PenGPT de Sam Greydanus y se hizo fine-tuning sobre el dataset Lucasgitguy-co/LvW-Handwriting-PenGPT, compuesto por 75 palabras y pares de letras trazados manualmente desde una unica pagina fotografiada del autor.

El entrenamiento consistio en 1.000 pasos de 48 palabras, con tasa de aprendizaje 5e-4, aproximadamente 10 minutos en un Apple M4. Tres cuartas partes de cada lote eran palabras del autor y el resto palabras generadas por el modelo original en sus propias manos para preservar la capacidad ortografica. El script de fine-tuning es publico (finetune.py).

## Capacidades

- Generacion de texto manuscrito como trazos vectoriales (vector graphics) en neerlandes e ingles, con el estilo caligrafico especifico del autor.
- Soporte de letras, digitos y signos de puntuacion `. , : ; ? !` (los digitos distintos de 4 y 0 son inferidos, no entrenados).
- Salida en SVG y conversion a G-code para plotters de boligrafo (flag `--gcode`).
- Renderizado sobre papel rayado mediante la opcion `--page`.
- Generacion reproducible con control de variabilidad mediante `--seed`, `--temperature` y `--top_k` (ejemplos de la model card usan temperature 0.4 y top_k 5).
- Ejecucion completamente offline en multiples runtimes (numpy, safetensors, GGUF, ONNX, OpenVINO, MLX).
- No es un modelo de chat ni de lenguaje natural: no soporta tool calling, agentes ni razonamiento multi-paso, y su "generacion de texto" se limita a la forma de escribir palabras, no a la prediccion semantica de contenido.

## Casos de uso

- Personalizacion de firmas y notas manuscritas: el modelo reproduce trazos con rasgos propios (como la "l" o la "f" caracteristicas del autor) en palabras no presentes en la pagina de entrenamiento, util para generar documentacion con estilo manuscrito coherente.
- Relleno de tarjetas y carteles con texto neerlandes o ingles: usando `--page` y SVG se obtienen notas manuscritas renderizables a cualquier resolucion, adecuadas para impresion o web.
- Ploteo fisico con plotter: la exportacion a G-code (`--gcode`) permite controlar un plotter de boligrafo para escribir textos reales en papel con el estilo entrenado.
- Generacion de datasets sinteticos de escritura manuscrita para entrenar o evaluar OCR: el modelo puede producir muestras etiquetadas en neerlandes e ingles; el autor indica que la utilidad para entrenar OCR no esta verificada.
- Aplicaciones artisticas y de diseno grafico: la salida vectorial SVG se integra en flujos de diseno para crear tipografias o elementos caligraficos personalizados.
- Demos locales y prototipado offline: con `pip install numpy` y un unico fichero `pen.py` el modelo se ejecuta sin GPU ni conexion, adecuado para entornos educativos o de investigacion con hardware modesto.
- Pruebas de robustez de pipelines de reconocimiento de escritura: con 85,5 % de palabras legibles en el primer intento sobre 106.994 pruebas, sirve para generar negativos y positivos controlados en evaluacion de sistemas OCR.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos de verificacion propios son los siguientes:

| Prueba | Resultado |
|---|---|
| Palabras legibles al primer intento (verificacion con TrOCR) | 85,5 % de 106.994 |
| npz, safetensors y MLX frente a PyTorch (10 textos, mano del autor) | los mismos trazos en los 10 |
| safetensors, GGUF, ONNX y OpenVINO frente a PyTorch (20 textos, otras manos) | los mismos trazos en los 20 |
| Copias de 8 bits | escritura distinta al original; no incluidas |
| Validez del propio comprobador | acepta el 90 % de palabras reales del autor y el 52 % al cambiar una letra de la etiqueta |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, al tratarse de 6,08 M de parametros (perfil de unos pocos MB en float32 en formato npz, dentro de un repo de 0,1 GB). No se proporciona una cifra exacta de VRAM en la model card.
- GPU recomendadas: no se especifican; el hardware citado para entrenamiento es un Apple M4 (unos 10 minutos para 1.000 pasos).
- Cabe con holgura en cualquier GPU de consumo y tambien en CPU, Raspberry Pi o dispositivos con MLX/OpenVINO.
- Opciones de despliegue: script `pen.py` con numpy; safetensors con `pip install safetensors`; GGUF con `pip install gguf` (llama.cpp y Ollama no pueden ejecutarlo); backend `backends.py --runtime onnx`, `openvino` o `mlx`; PyTorch mediante `pengpt.py` de PenGPT-Local.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PenGPT Local LvW 0.1 | 6,08 M | no disponible | 85,5 % legibilidad TrOCR (106.994 palabras) en mano personalizada | Apache 2.0 | HF, multiples formatos (npz, safetensors, GGUF, ONNX, OpenVINO, MLX) |
| PenGPT-Local (Gitguy268) | no disponible | no disponible | Copia estilo sin entrenamiento; falla en rasgos atipicos como "l" y "f" del autor | Apache 2.0 (base) | Repositorio GitHub y HF |
| PenGPT original (Sam Greydanus) | no disponible | no disponible | Modelo generativo de trazos base; manos propias, no ajustado a escritura personal | Apache 2.0 | GitHub y HF |

## Limitaciones y advertencias

- La pagina de entrenamiento no contiene digitos salvo 4 y 0; el resto de digitos son una suposicion del modelo.
- No entrenado con tildes, comillas, guiones ni el simbolo €; los dos puntos y punto y coma finales suelen salir mal.
- Entrenado con palabras de hasta 12 caracteres; las mas largas pueden fallar.
- A veces produce letras descuidadas u omite puntos finales; se recomienda probar otra semilla (`--seed`).
- Los estilos originales de PenGPT siguen presentes en el fichero de pesos; el autor solo verifico su propia mano.
- Riesgo de suplantacion: el propio autor pide no usar el modelo para hacer pasar escritura por la suya. Restriccion etica, no tecnica, bajo Apache 2.0.
- La utilidad para entrenar OCR no esta verificada, ni tampoco la discriminabilidad humana frente a la escritura real del autor.
- Licencia Apache 2.0 permite uso comercial, pero el NOTICE recoge las fuentes y procedencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/PenGPT-local-LvW-0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/LvW-Handwriting-PenGPT
- Dataset de la pagina fotografiada: https://huggingface.co/datasets/Lucasgitguy-co/LvW-Handwriting-2026
- Modelo PenGPT-Local: https://huggingface.co/Lucasgitguy-co/PenGPT-Local
- Repositorio PenGPT-Local: https://github.com/Gitguy268/PenGPT-Local
- Repositorio LvW-Handwriting (script finetune.py): https://github.com/Gitguy268/LvW-Handwriting/blob/main/finetune.py
- PenGPT original (Sam Greydanus): https://github.com/greydanus/pengpt
