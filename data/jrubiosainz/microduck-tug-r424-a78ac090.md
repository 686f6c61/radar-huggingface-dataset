# jrubiosainz/microduck-tug-r424-a78ac090

## Resumen

`jrubiosainz/microduck-tug-r424-a78ac090` es una política de control entrenada y optimizada para la modalidad Tug of War de la Microduck Arena, un entorno de simulación de robótica alojado en Hugging Face Spaces y mantenido por Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que produce acciones motoras para un robot simulado que compite tirando de una cuerda, y el propio autor advierte explícitamente que no debe usarse como controlador de un robot real.

El modelo es un remix de búsqueda sobre políticas publicadas por la comunidad: cada combate de clasificación («rating bout») parte de la mejor política publicada para una semilla concreta y añade una búsqueda propia que ajusta un puñado de acciones cerca del final del episodio, validando cada cambio mediante repetición sobre el código oficial de la Arena. El resultado es una puntuación media de 169,045597 cm en cinco combates, con mejoras que van de 0,000721 cm a 0,085860 cm sobre las políticas de origen.

La relevancia de esta ficha es metodológica más que de producto: ilustra un patrón de trabajo colaborativo donde la telemetría de un benchmark de simulación se convierte en el activo principal y donde la reproducibilidad (hashes, recibos de repetición, dos procesos independientes) sustituye a las métricas habituales de un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal exportada a ONNX; librería `microduck`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (control por episodio de simulación; no hay ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica, no genera texto) |
| Licencia | No disponible (el autor declara que las fuentes no relicencian su trabajo; solo `alexhegit` publica bajo Apache-2.0) |
| Formato de pesos | ONNX (`microduck`, ONNX Runtime 1.24.4 en la validación) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red. Por el pipeline declarado (`robotics`) y la librería (`microduck`), se trata de una política que mapea observaciones del entorno simulado a acciones discretas o continuas, empaquetada como grafo ONNX para su ejecución en ONNX Runtime. El autor no publica capas, dimensiones de capas ocultas, número de parámetros ni función de pérdida.

El entrenamiento es de naturaleza mixta. Por un lado, la política base de los combates de la copa proviene de una cadena de fine-tuning comunitario: `microduck-tug-cup8-a66-g66-centre`, construida sobre el fine-tuning de `alinalabaz` de `rumezhak/tug-cup7-tug14-search-own`, que a su vez parte de `DenRakEiw/songkran-duck-tug14`. Por otro, los combates de clasificación se obtienen mediante una búsqueda local sobre políticas preexistentes: se parte del mejor episodio publicado para cada semilla, se mutan unas pocas acciones cercanas al final del combate, se repite el episodio con el código oficial de la Arena y solo se conserva la mutación si la puntuación mejora. Las 26 primeras acciones de cada combate quedan intactas. No se documenta uso de RLHF, DPO ni aprendizaje por refuerzo convencional en esta fase de búsqueda.

## Capacidades

- Control motor en simulación para la tarea Tug of War de la Microduck Arena, optimizando la distancia de arrastre en centímetros.
- Ejecución de políticas preentrenadas con ajustes locales de acción (búsqueda sobre los últimos pasos del episodio).
- Reutilización como política base para combates de la modalidad copa mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- Ejecución determinista y replicable: dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 produjeron los mismos cinco resultados y la misma traza.
- Exportación a ONNX para despliegue en ONNX Runtime sobre x86_64.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Investigación en búsqueda local sobre políticas: el modelo sirve como referencia de cómo una mutación de pocas acciones cerca del final de un episodio puede mejorar una puntuación sin reentrenar la red completa, y permite reproducir el experimento con el hash SHA-256 documentado.
- Evaluación de reproducibilidad en entornos físicos simulados: los recibos de repetición (`x86-replay-receipt.json`) y la doble ejecución permiten auditar que MuJoCo y ONNX Runtime producen resultados idénticos, algo útil para validar versiones de dependencias antes de actualizarlas.
- Benchmarking comunitario en la Microduck Arena: la política puede registrarse como entrada en el espacio oficial para comparar su media de 169,045597 cm frente a otras políticas publicadas en las mismas cinco semillas.
- Construcción de políticas base para nuevas rondas: al heredar la red de `tug-cup8-a66-g66-centre`, este repositorio puede servir como punto de partida para combates de copa y posterior fine-tuning por parte de otros autores.
- Docencia sobre cadenas de derivación en modelos abiertos: el campo `base_model` enumera veinte revisiones de origen, lo que convierte este modelo en un caso práctico de trazabilidad y atribución en plataformas de modelos.
- Análisis de licencias en proyectos colaborativos: la advertencia del autor sobre fuentes sin licencia declarada y el texto Apache-2.0 de `alexhegit` incluido en `NOTICE` sirven como ejemplo de gestión de cumplimiento en remixes comunitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido de métricas estándar de ML (MMLU, HumanEval, GSM8K). Los únicos datos de rendimiento son las puntuaciones de la Microduck Arena, en centímetros:

| Combate | Puntuacion (cm) | Politica de origen | Ganancia de la busqueda (cm) |
|---|---|---|---|
| Seed 1 | 169.07323 | DenRakEiw `git-pull-force-v17zs-169009` (169.07144) | 0.001794 |
| Seed 2 | 169.21837 | alinalabaz `tug-rating-v66` (169.13251) | 0.085860 |
| Seed 3 | 168.90827 | alinalabaz `tug-rating-v69` (168.82384) | 0.084430 |
| Seed 4 | 169.47007 | DenRakEiw `git-pull-force-v17zm-169009` (169.46935) | 0.000721 |
| Seed 5 | 168.55804 | DenRakEiw `git-pull-force-v17zt-169011` (168.55804) | 0.0 (25 valores de accion ajustados) |

Media sobre las cinco semillas: 169,045597 cm. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio se declara como 0,0 GB y no se publican recuentos de parámetros ni tamaño del fichero ONNX.
- GPU recomendadas: no disponible. El propio autor no recomienda uso en hardware físico; la validación se realizó en procesos Linux x86_64 sobre el runner 5 de la Arena.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: ejecución con ONNX Runtime 1.24.4 (versión usada en la validación), numpy 2.4.1 y MuJoCo 3.10.0 con Python, integrada en el código de la Microduck Arena. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con el hecho de que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Todas las alternativas pertenecen a la misma categoría, políticas de control para la Microduck Arena. No hay datos públicos de parámetros ni de contexto para ninguna de ellas.

| Modelo | Tipo | Puntuacion / rol | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r424-a78ac090` | Remix de búsqueda sobre politicas | 169.045597 cm de media en 5 semillas | No disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v66` | Politica base | 169.13251 cm en Seed 2 | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Politica base | 169.07144 cm en Seed 1 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Politica base de copa | Red que juega el resto de combates | No disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor indica de forma explícita que no es un controlador para un robot real; trasladar las acciones a hardware físico no está validado y puede ser peligroso.
- Licencia sin definir: las fuentes de las que deriva declaran que su trabajo no se relicencia, y el autor reconoce no haber contactado con los autores originales antes de publicar; cualquier uso comercial queda sujeto a revisión legal.
- Cobertura de evaluación estrecha: solo cinco semillas de ranking más los combates de copa, sin intervalos de confianza ni análisis de varianza entre ejecuciones.
- Sobreadaptación a las semillas evaluadas: la búsqueda muta acciones específicas del tramo final de cada combate, de modo que la mejora no se transfiere necesariamente a semillas distintas.
- Sin control sobre el marco concreto de dependencias: la reproducibilidad queda ligada a numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras plataformas no están verificadas.
- Repositorio de tamaño nulo en la información de la plataforma (0,0 GB) y 0 descargas, lo que sugiere que los artefactos pueden no estar accesibles o que la publicación es reciente.
- No apto para tareas de lenguaje, visión o razonamiento: carece de cualquier capacidad de este tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r424-a78ac090
- Microduck Arena (Hugging Face Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes citadas en el README: `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v69`, `alinalabaz/microduck-tug-cup8`, `DenRakEiw/microduck-git-pull-force-v17zs-169009`, `DenRakEiw/microduck-git-pull-force-v17zm-169009`, `DenRakEiw/microduck-git-pull-force-v17zt-169011`, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm`
- Fichero de evidencia mencionado: `x86-replay-receipt.json` (en el propio repositorio)
- Fichero de atribución mencionado: `NOTICE` (en el propio repositorio)
