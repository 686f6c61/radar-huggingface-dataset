# jrubiosainz/microduck-sock-heist-relay61-remix-e2847359

## Resumen

`microduck-sock-heist-relay61-remix-e2847359` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face. Se trata de una entrada para la prueba "Microduck Arena 6 m Sock Heist", un entorno de simulación en el que un robot de locomoción debe recorrer esa distancia en el menor tiempo posible. El modelo se presenta en formato ONNX y pertenece a la librería `microduck`, con pipeline declarado `robotics`.

La política no es un modelo generativo de lenguaje ni un controlador generalista: reproduce acciones grabadas sobre los cinco arranques oficiales de la prueba, por lo que su alcance se limita a esas condiciones. Según su model card, se trata de una mezcla (merge) de dos entradas anteriores del mismo autor (`sock-heist-relay16-remix-f556ca52` y `sock-heist-relay10-remix-5a91b38a`), refinadas mediante búsqueda propia para mejorar el tiempo en tres de los cinco arranques.

El resultado declarado es un tiempo medio de **4,471 s** en los cinco arranques oficiales, medido dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). No hay información pública sobre arquitectura de red, número de parámetros ni licencia, y el repositorio figura con un tamaño de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política ONNX para simulación robótica; sin detalle de red en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (distribución en ONNX) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (las fuentes declaran no tener licencia; el autor indica explícitamente que no relicencia trabajo ajeno) |
| Formato de pesos | ONNX (requiere ONNX Runtime 1.24.4 según el recibo de medición) |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red concreta. Las etiquetas indican `onnx`, `microduck-policy` y `robotics`, y la model card menciona que la política "reproduce acciones grabadas" en los cinco arranques oficiales del "6 m Sock Heist", lo que sugiere una política entrenada o buscada sobre un entorno simulado de MuJoCo y ejecutada mediante ONNX Runtime. La model card también referencia la idea de "nearest-row lookup" tomada de `a1rb4Ck/microduck-heist`, pero no detalla cómo se integra dicha técnica en esta política.

El proceso de construcción es un merge de dos modelos base (`sock-heist-relay16-remix-f556ca52` y `sock-heist-relay10-remix-5a91b38a`), seguido de una búsqueda propia del autor para optimizar los tiempos en los arranques 1, 2 y 5. Los arranques 3 y 4 se mantienen sin cambios respecto a `sock-heist-relay10-remix-5a91b38a`. No se documentan datos de entrenamiento, número de tokens, composición de dataset ni método de optimización (RL, evolutionary search, etc.) más allá de la mención genérica a "nuestra búsqueda".

## Capacidades

- Política de locomoción en simulación para el entorno "6 m Sock Heist" de Microduck Arena, restringida a los cinco arranques oficiales.
- Ejecución determinista: la card indica que reproduce trazas de acciones grabadas, con el mismo tiempo y traza en dos mediciones consecutivas.
- Inferencia mediante ONNX Runtime 1.24.4 sobre Linux x86_64, con MuJoCo 3.10.0 y numpy 2.4.1.
- Mejora de tiempo respecto a sus modelos base: 4,285 s en el arranque 1 (frente a 4,295 s), 4,775 s en el arranque 2 (frente a 4,785 s) y 4,470 s en el arranque 5 (frente a 4,480 s).
- No soporta tool calling, agentes, generación de texto, matemáticas, visión, audio ni capacidades multilingües: no es un modelo de esas características.
- Verificación criptográfica opcional mediante SHA-256 de la política: `e2847359f0e05fbee78d1b19e868737f0e023f20497ede115ceb4fbd38b04a3c`.

## Casos de uso

- Evaluación comparativa en Microduck Arena: el modelo sirve como entrada de referencia para medir el tiempo de recorrido de 6 m en el "Sock Heist", con marca media de 4,471 s y verificación por traza.
- Reproducción de resultados: investigadores que quieran replicar exactamente las mediciones pueden usar la política junto con el runner 5 de la Arena y el recibo `x86-replay-receipt.json` para confirmar los tiempos.
- Línea base en búsquedas de políticas: al ser un merge de dos entradas previas, resulta útil como punto de partida documentado para experimentos que comparen con la línea `sock-heist-relay*`.
- Integración en pipelines de benchmark en CI: la distribución ONNX y la versión fijada de ONNX Runtime permiten ejecutar la política dentro de un job automatizado de evaluación en Linux x86_64.
- Estudio de técnicas de merge de políticas: la card documenta qué arranques provienen de qué base y qué mejoras se añadieron, lo que permite analizar el efecto del merge y de la búsqueda posterior en cada escenario.
- Referencia para políticas "nearest-row lookup": dado que la idea se atribuye a `a1rb4Ck/microduck-heist`, el modelo puede servir como caso práctico en comparativas de implementaciones de esa estrategia en el mismo entorno simulado.
- Auditoría de atribución y licencias: el repositorio incluye `CREDITS` y `NOTICE` que fijan revisiones de las fuentes, útil como ejemplo de trazabilidad en políticas derivadas de terceros sin licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son las marcas de tiempo de la propia prueba.

| Arranque | Tiempo (s) | Origen según la card |
|---|---:|---|
| 1 | 4,285 | Base `sock-heist-relay16-remix-f556ca52` (4,295 s), mejorado 10 ms por búsqueda propia |
| 2 | 4,775 | Base `sock-heist-relay10-remix-5a91b38a` (4,785 s), mejorado 10 ms por búsqueda propia, arranque incluido |
| 3 | 4,375 | Base `sock-heist-relay10-remix-5a91b38a`, sin cambios |
| 4 | 4,450 | Base `sock-heist-relay10-remix-5a91b38a`, sin cambios |
| 5 | 4,470 | Base `sock-heist-relay10-remix-5a91b38a` (4,480 s), mejorado 10 ms por búsqueda propia |
| **Media** | **4,471** | Medida dos veces en Linux x86_64 con el runner 5 |

Condiciones de medición declaradas: Linux x86_64, runner 5 de la Arena, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, con "los mismos tiempos y traza" en las dos pasadas. No se publican latencias de inferencia por paso ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio figura como 0,0 GB, pero no se especifica el número de parámetros ni huella de memoria del runtime.
- GPU recomendadas: no disponible. El modelo se distribuye en ONNX y las mediciones publicadas son sobre Linux x86_64 con ONNX Runtime; no se menciona si la ejecución fue con CPU o con acelerador GPU.
- Compatibilidad con GPU de consumo: no disponible. Sin datos de parámetros ni de formato de operator set, no se puede confirmar.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0 y numpy 2.4.1, dentro del runner 5 de Microduck Arena.
- Latencia y throughput: no disponibles a nivel de inferencia; únicamente se conocen los tiempos totales de recorrido por arranque (entre 4,285 s y 4,775 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-sock-heist-relay61-remix-e2847359` | No disponible | No disponible | 4,471 | No disponible | Hugging Face, ONNX |
| `jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52` | No disponible | No disponible | 4,295 s en arranque 1, 4,475 s en arranque 2 y 4,470 s en arranque 5 como base del merge | No disponible | Hugging Face |
| `jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a` | No disponible | No disponible | Base de los arranques 2, 3, 4 y 5 (4,785; 4,375; 4,450 y 4,480 s respectivamente) | No disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | No disponible | No disponible | No disponible | No disponible | Referenciado como origen de la idea de "nearest-row lookup" |

La comparativa directa está limitada porque ninguna de las entradas consultadas publica parámetros, contexto ni latencia de inferencia; la única magnitud comparable es el tiempo total de recorrido en los arranques oficiales.

## Limitaciones y advertencias

- **Alcance restringido a simulación**: la card indica que el modelo es "simulation only" y "not a controller for a real robot", por lo que no debe emplearse en hardware físico.
- **Sobrerajuste a los arranques oficiales**: la política reproduce acciones grabadas sobre los cinco arranques del "6 m Sock Heist" y no es un caminador general; no se ha demostrado capacidad de generalización a posiciones iniciales, terrenos u objetivos distintos.
- **Licencia indefinida**: las fuentes no declaran licencia y el autor indica que no relicencia el trabajo de terceros, sin haber pedido autorización previa a los autores citados. Uso comercial y redistribución quedan en un marco ambiguo que exige revisar `CREDITS` y `NOTICE` y, si procede, contactar con los autores.
- **Atribución parcial desconocida**: los propios modelos base remiten a otras fuentes cuyos créditos no se enumeran en esta ficha; la cadena de autoría real puede ser más larga que los dos modelos referenciados.
- **Riesgo de no reproducibilidad fuera del entorno exacto**: los tiempos declarados dependen de versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y del runner 5 de la Arena; otras versiones o plataformas pueden alterar resultados.
- **Sin datos de robustez ni sesgos**: al ser una política de control con perfil de benchmark, no hay análisis de robustez a perturbaciones, ruido de estado o variaciones del entorno.
- **Advertencia de autoría**: la card incluye un aviso explícito de que, si algún autor se opone, se abra una discusión en el repositorio; conviene tenerlo presente antes de reutilizar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay61-remix-e2847359
- Base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52
- Base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a
- Referencia de la idea de "nearest-row lookup": https://huggingface.co/a1rb4Ck/microduck-heist
- Recibo de reproducción citado en la card: `x86-replay-receipt.json` (en el repositorio del modelo)
- Ficheros de créditos y avisos citados: `CREDITS` y `NOTICE` (en el repositorio del modelo)
