# aivora-ai/chessora-v1-lite-ultra

## Resumen

Chessora V1 Lite Ultra es un modelo neuronal compacto de política y valor para ajedrez, desarrollado por aivora-ai y distribuido en formato Safetensors. No es un modelo de lenguaje ni un transformer generativo: se trata de una red residual convolucional personalizada que recibe una representacion de 18 planos del tablero y devuelve logits de política de movimientos junto con logits de resultado (victoria, tablas o derrota). Con aproximadamente 6,81 millones de parametros y un tamano de repositorio de 0,1 GB, esta pensado para integrarse en un motor de ajedrez externo (Chess-Engine) que aporte validacion de legalidad y busqueda.

El modelo resuelve el problema concreto de proponer y puntuar movimientos dentro de un pipeline de ajedrez, no el de generar texto. Su relevancia es la de un componente ligero y facil de desplegar para experimentacion en ajedrez por computadora, con licencia MIT y un checkpoint unico. La model card advierte explicitamente de que no es una aplicacion de ajedrez independiente ni un modelo de Transformers, y de que su fuerza de juego depende de la profundidad de busqueda del motor que lo envuelva.

No se dispone de datos de idiomas, benchmarks ni Elo verificado en la informacion proporcionada. El autor indica que no hay resultados de fuerza de juego independientemente verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual convolucional personalizada (64 canales, 3 bloques residuales) |
| Parametros totales | 6.812.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 18 planos de tablero) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Safetensors (state dictionary con configuracion en metadatos) |

## Arquitectura y entrenamiento

La arquitectura es una red residual convolucional a medida con 64 canales y 3 bloques residuales. La entrada son 18 planos que codifican la posicion de las piezas, el turno de juego, los derechos de enroque y la casilla de captura al paso. La salida consta de dos cabezas: logits de política de movimientos y logits de resultado victoria/tablas/derrota. El checkpoint es un state dictionary en Safetensors que incluye la configuracion de arquitectura (`model_config`) en sus metadatos, lo que permite reconstruir la clase `ChessNet` del proyecto Chess-Engine y cargar los pesos directamente.

No se proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de refuerzo o ajuste fino. La model card no documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el diseno es el de una red convolucional pequena orientada a inferencia rapida dentro de un motor con busqueda.

## Capacidades

- Evaluacion de posiciones de ajedrez mediante 18 planos de entrada.
- Generacion de logits de política de movimientos (propuesta de jugadas).
- Puntuacion de resultado esperado (victoria, tablas, derrota).
- Integracion con validacion de legalidad y busqueda del proyecto Chess-Engine.
- Carga directa de pesos Safetensors con metadatos de configuracion.
- Inferencia en CPU o GPU mediante el selector de dispositivo del motor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Motor de ajedrez de escritorio: el modelo actua como evaluador de política y valor dentro de Chess-Engine, que aplica validacion de legalidad y busqueda en profundidad configurable (por ejemplo, `depth=3`).
- Analisis de partidas: puntuar posiciones intermedias para detectar errores y comparar la evaluacion del modelo con la de un motor clasico.
- Entrenamiento por refuerzo o destilacion: usar los logits de política y valor como red base para experimentos de self-play en un pipeline propio.
- Prototipado educativo: modelo pequeno (6,81 M de parametros) y ligero (0,1 GB) adecuado para ensenar como se combina una red neuronal con un motor de busqueda.
- Investigacion en ajedrez por computadora: banco de pruebas para comparar arquitecturas convolucionales pequenas frente a redes mayores.
- Despliegue en entornos con recursos limitados: al ser un checkpoint de 0,1 GB, puede cargarse en maquinas modestas para inferencia de posiciones sin busqueda profunda.
- Integracion en herramientas de analisis por lotes: procesar posiciones de una base de datos de partidas para generar evaluaciones y estadisticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se proporciona una calificacion Elo ni resultados de benchmark verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6,81 M de parametros en precision completa el checkpoint ocupa aproximadamente 27 MB en memoria, y el repositorio completo 0,1 GB.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el modelo es lo bastante pequeno para ejecutarse en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch y Safetensors a traves del proyecto Chess-Engine; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la profundidad de busqueda del motor y del hardware.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una aplicacion de ajedrez independiente; requiere el proyecto Chess-Engine para validar legalidad y seleccionar movimientos.
- No hay Elo ni benchmark verificado; la fuerza de juego depende de la profundidad de busqueda y de la evaluacion del motor circundante.
- El autor senala que seria deseable una prueba independiente de fuerza de juego.
- No se documentan sesgos, datos de entrenamiento ni composicion del dataset, lo que limita la evaluacion de riesgos.
- La licencia del repositorio es MIT, pero la model card advierte de que deben revisarse los terminos del proyecto y del dataset antes de redistribuir un paquete combinado o los datos de entrenamiento.
- No se dispone de informacion sobre cuantizacion, latencia o soporte de plataformas de despliegue estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aivora-ai/chessora-v1-lite-ultra
- DOI asociado: doi:10.57967/hf/11730
- Repositorio Chess-Engine: no disponible en la informacion proporcionada.
