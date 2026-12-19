# alinalabaz/microduck-tug-rating-v6

## Resumen

`microduck-tug-rating-v6` es una politica de control para el entorno de simulacion Microduck Arena, concretamente para la prueba de Tug of War (tira y afloja) de robots tipo pato. Lo publica el usuario `alinalabaz` como un unico archivo ONNX que recibe 61 observaciones y emite 14 acciones, orientado a la libreria `microduck` y con pipeline `robotics`. No es un modelo de lenguaje: es una politica de control entrenada por busqueda local y fusion de politicas existentes.

El modelo es explicitamente un remix. Combina cinco "tapes" de acciones en bucle abierto para las cinco rondas de rating (procedentes de `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, con pequenas mejoras por busqueda local del autor) y, para el resto de rondas (todas las de tipo cup), delega sin cambios en `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`.

Su relevancia es acotada: sirve como entrada competitiva en la Microduck Arena (puntuacion de rating medida de 169.00005 cm) y como ejemplo de metodologia de optimizacion de politicas de control en simulacion. El propio autor advierte que es solo para simulacion y no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal empaquetada en ONNX; 61 observaciones de entrada, 14 acciones de salida; incluye tapes de acciones en bucle abierto para las rondas de rating |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (unico artefacto ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La politica combina dos mecanismos. Para las cinco rondas de rating, reconoce el inicio de ronda a partir de los angulos articulares de la pose inicial y reproduce un tape de acciones en bucle abierto, indexado por la accion emitida en el paso anterior. Para cualquier otra ronda (todas las de tipo cup), ejecuta directamente la politica de `rumezhak/microduck-tug-cup7-tug14-search-own` (revision `916771bdb7e9273f943ec581f8b6783e2aa2d125`), con pesos sin modificar, desde el primer paso; como las rondas cup parten de una semilla aleatoria secreta, ningun tape llega a activarse en ese caso.

El entrenamiento no es un entrenamiento clasico con dataset. Los tapes de rating se grabaron de las politicas de `jrubiosainz` y despues se optimizaron con una busqueda local estocastica que modifica unas pocas acciones cerca del final de la ronda, reproduce la ronda en el evaluador oficial de la Arena y conserva el cambio si mejora la puntuacion. Las mejoras obtenidas son pequenas: +0,00002 cm, +0,00060 cm y +0,00025 cm sobre las puntuaciones originales en tres de las cinco semillas. La puntuacion de una ronda de rating es la posicion del marcador cuando el pato de referencia cae al pozo, un numero de 32 bits, por lo que los incrementos minimos son de 0,000006 cm.

## Capacidades

- Control de un robot simulado tipo pato en el entorno Microduck Arena, tarea Tug of War.
- Reconocimiento de la pose inicial de las rondas de rating y reproduccion del tape correspondiente.
- Ejecucion de una politica de control de 61 entradas y 14 salidas para el resto de rondas.
- Inferencia muy rapida: aproximadamente 0,1 ms por respuesta segun la model card.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Competicion en la Microduck Arena: el modelo se sube como entrada al espacio de la Arena para disputar rondas de rating y cup, con una puntuacion de rating medida de 169.00005 cm.
- Evaluacion comparativa de politicas de control: sirve como referencia para medir otras politicas de Tug of War frente a un oponente con rendimiento conocido.
- Investigacion en optimizacion de politicas: la metodologia de busqueda local sobre tapes de acciones en bucle abierto es replicable para mejorar politicas existentes con incrementos pequenos pero medibles.
- Integracion en pipelines de simulacion con MuJoCo: al ser un unico archivo ONNX de 61 a 14, se puede cargar en un runner de simulacion (la model card cita MuJoCo 3.10.0 y runner version 5) sin dependencias de modelos grandes.
- Pruebas de robustez de entornos simulados: permite ejecutar miles de rondas (el autor reporta 3060 rondas en su analisis de entradas cup) para estudiar el comportamiento de politicas frente a semillas aleatorias.
- Docencia y experimentacion en robotica simulada: ejemplo compacto de politica neuronal para un entorno de control con observaciones y acciones de baja dimension.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion de rating (evaluador oficial `arena.evaluate`, x86-64 Linux, MuJoCo 3.10.0, runner version 5) | 169.00005 cm (169.000053) |
| Rondas `pit_won` | 5 |
| Comparacion con `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd` | 168.999879 cm frente a 169.000053 cm |
| Rondas cup contra cuatro oponentes distintos (24 rondas, semillas aleatorias) | mismo resultado paso a paso que `tug-cup7-tug14-search-own` sin el empaquetado |
| Latencia por respuesta | aproximadamente 0,1 ms |

El autor tambien reporta un analisis de 3060 rondas cup entre las 17 entradas mas fuertes: la politica de `rumezhak` gano el 82 % de sus rondas, `jrubiosainz/microduck-tug-cup7-rocm-lastre008` el 71 % y `DenRakEiw/microduck-songkran-duck-tug14` el 70 %, con resultados parejos entre las tres (9-7 y 6-6 a favor de la de `rumezhak`).

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto ONNX es muy pequeno (el tamano del repositorio aparece como 0.0 GB) y la inferencia tarda aproximadamente 0,1 ms, por lo que cabe en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no disponible; no requiere GPU dedicada segun los datos de la model card.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer, aunque no se especifican modelos concretos.
- Opciones de despliegue: ejecucion via ONNX Runtime dentro del runner de la Microduck Arena (MuJoCo 3.10.0, runner version 5); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: aproximadamente 0,1 ms por respuesta.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion de rating | Uso en cup | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v6` | Politica ONNX (remix) | 169.00005 cm | Usa `rumezhak` sin cambios | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd` | Politica de control | 168.999879 cm | no disponible | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica de control | no disponible | 82 % de victorias en el analisis del autor | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Politica de control | no disponible | 70 % de victorias en el analisis del autor | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulacion: la model card indica explicitamente que no es un controlador para un robot real.
- Es un remix de politicas ajenas: los tapes de rating proceden de `jrubiosainz` y la politica cup de `rumezhak`, que a su vez deriva de `DenRakEiw`; el autor no relicencia el trabajo de terceros ni pidio permiso antes de publicar.
- Las mejoras sobre las politicas originales son minimas (entre 0,00002 y 0,00060 cm), dentro del orden de magnitud del paso de puntuacion de 0,000006 cm.
- Las rondas de rating dependen de tapes en bucle abierto: solo funcionan si la pose inicial coincide con la esperada; en rondas cup con semilla aleatoria nunca se activan.
- El autor no sabe cual de las dos entradas (`rocm-2c9884b2` o la de GinDuck "Tug Norris") se grabo primero, por lo que la atribucion de los tapes es incierta.
- Licencia no disponible: no hay informacion sobre condiciones de uso comercial.
- Sin datos de sesgos, alucinacion o limitaciones de idioma, porque no es un modelo de lenguaje.
- El propio autor indica que un asistente de IA construyo y midio esta entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v6
- Espacio Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
