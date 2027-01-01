# AlmostNobody/Zermelo-25M

## Resumen
Zermelo-25M es un modelo de ajedrez de aproximadamente 25,4 millones de parametros desarrollado por AlmostNobody bajo licencia MIT. Su objetivo es actuar como motor de ajedrez y politica de seleccion de movimientos, empleando una arquitectura hibrida que combina Gated DeltaNet con atencion de sesgo bidimensional (2D-Bias Attention) y 3x Recurrent Depth loops. Se entrena mediante destilacion accion-valor desde Stockfish sobre el conjunto de datos prdev/chessbench-full-policy-value.

El modelo se publica con pesos en formato probablemente safetensors (el repositorio ocupa 0,2 GB), pero la informacion disponible no detalla el formato exacto ni los tipos de cuantizacion soportados. Su relevancia actual reside en explorar arquitecturas hibridas lineales-recurrentes aplicadas al dominio del ajedrez, con la promesa de ofrecer una alternativa compacta y eficiente a los grandes transformers de atencion completa.

No se han publicado datos sobre idiomas soportados, pipeline, demos ni descargas, y el entrenamiento se encuentra en una fase temprana (solo 20,2 millones de tokens vistos de un objetivo de 2.000 millones y 579 pasos globales), por lo que su rendimiento real es limitado a dia de hoy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + 2D-Bias Attention con 3x Recurrent Depth loops |
| Parametros totales | ~25,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors (inferido por tamano de repo, no confirmado) |

## Arquitectura y entrenamiento
Zermelo-25M utiliza una arquitectura hibrida que combina Gated DeltaNet, un mecanismo de atencion lineal/recurrente, con una capa de atencion de sesgo bidimensional (2D-Bias Attention) orientada a representar el tablero de ajedrez como una cuadricula 2D. Ademas, incorpora 3x Recurrent Depth loops, que repiten el paso por los bloques para aumentar la profundidad efectiva sin incrementar el numero de parametros.

El entrenamiento se realiza mediante destilacion accion-valor desde Stockfish sobre el dataset prdev/chessbench-full-policy-value, usando el optimizador Hyperball Muon (Muon-H). En el momento de la publicacion se registran 20.158.464 tokens vistos (frente a un objetivo de 2.000.000.000), 579 pasos globales, shard index 0 y una loss mas reciente de 3,9487. No se especifica en la informacion disponible si se emplean tecnicas adicionales de RLHF, DPO ni el numero total de datos de entrenamiento planificados.

## Capacidades
- Generacion de movimientos de ajedrez y evaluacion de posiciones (politica y valor).
- Busqueda integrada: el script de ejemplo play.py sugiere soporte para MCTS ligero de 200 nodos (searchless) y de 300 nodos.
- Ejecucion como motor UCI (via `python play.py uci 300`).
- Razonamiento de juego mediante bucles recurrentes de profundidad 3x.
- No se dispone de informacion sobre tool calling, function calling, agentes, capacidades multilingues ni vision/audio.
- No disponible: capacidades de texto generico, codigo o matematicas fuera del dominio del ajedrez.

## Casos de uso
- Motor de ajedrez embebido en aplicaciones educativas: al soportar UCI, puede integrarse como backend en tableros interactivos para analizar posiciones y sugerir movimientos, con un coste computacional muy bajo gracias a sus 25M de parametros.
- Analisis de partidas en pipelines offline: el modelo puede evaluar posiciones y politicas en lote (batch) para generar informes de partidas o detectar errores, usando su salida de valor destilado de Stockfish.
- Bot de practica para plataformas de ajedrez: dada su licencia MIT y tamano reducido, puede desplegarse en servidores modestos para ofrecer niveles de juego intermedios con MCTS ligero.
- Investigacion en arquitecturas hibridas: sirve como banco de pruebas para estudiar Gated DeltaNet, 2D-Bias Attention y Recurrent Depth loops en un dominio con reglas estrictas y verificables.
- Generacion de datos sinteticos para entrenamiento: el modelo puede producir trayectorias de partida etiquetadas con su politica-valor, utiles para experimentos de auto-juego o destilacion adicional.
- Prototipos de interfaz AJAX/UCI para competiciones locales: al requerir pocos recursos, puede ejecutarse en entornos con CPU o GPU consumer para torneos internos o demos de bajo presupuesto.
- Test de robustez y seguridad: la implementacion UCI permite comparar sesgos y comportamientos anomalos frente a motores clasicos en condiciones controladas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con ~25,4 M de parametros en FP16 el peso rondaria 50 MB, y en FP32 unos 100 MB, por lo que es desplegable en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no disponible; al ser un modelo tan pequeno no se requiere A100/H100 para inferencia basica.
- Cabe en GPU consumer: si (ampliamente), aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: el script indicado es `play.py` con PyTorch y python-chess; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible.

## Limitaciones y advertencias
- Entrenamiento incompleto: solo 20,2M de tokens vistos de 2.000M planificados y 579 pasos; el rendimiento actual sera muy limitado y no representa el potencial final.
- Riesgo de alucinacion / movimientos ilegales: al ser un modelo de politica que genera movimientos, existen riesgos de jugadas invalidas que deben validarse con reglas de ajedrez (python-chess).
- Contexto: no disponible; no se especifica la longitud maxima de secuencia que soporta, lo que limita el analisis de partidas largas.
- Idiomas: no disponible, pero el dominio es exclusivamente el ajedrez, por lo que no debe usarse como modelo de lenguaje general.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de copyright.
- Caveats para produccion: sin benchmarks publicados ni pruebas de robustez; falta documentacion del formato de pesos exacto, tipos de cuantizacion y requisitos de despliegue escalable.
- Sesgo de destilacion: las recomendaciones heredan el sesgo de Stockfish y del dataset prdev/chessbench-full-policy-value; no se conoce la composicion del dataset.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/Zermelo-25M
- No se han encontrado en la busqueda web otros enlaces relevantes (papers, blogs, repositorios o demos).
