# abayb/inkling2-looped-lens

## Resumen

`abayb/inkling2-looped-lens` es un repositorio de pesos de lentes (lenses) publicados por el usuario abayb para el modelo base `thinkingmachines/Inkling-2-Mini`, en el marco del NDIF Looped Lens Challenge. No es un modelo generativo independiente: se trata de artefactos de interpretabilidad mecanística pensados para leer estados ocultos intermedios de un transformer con bucles (looped transformer) y proyectarlos al espacio de vocabulario.

El repositorio contiene cuatro ficheros safetensors versionados de forma acumulativa: el campeón v4 (`coda_v4_champion.safetensors`, 109,47 MB) y tres versiones anteriores conservadas para reproducibilidad (v3, v2 y v1), que suman un total de 1,1 GB en el repositorio. La lente v4 opera sobre diez puntos de visita concretos (`[24, 36, 40, 41, 42, 43, 44, 45, 46, 47]`) y combina rotaciones ortogonales puras, blanqueado de Mahalanobis no supervisado y una rama de visión sin parámetros entrenados.

Su relevancia es acotada pero específica: sirve como referencia reproducible para investigadores que analizan cómo evoluciona la representación interna de un transformer con reciclado de capas a lo largo de las iteraciones, y para participar o replicar resultados del citado challenge. No está pensado para despliegue en producción como modelo de chat o de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes de interpretabilidad sobre transformer con bucles (`thinkingmachines/Inkling-2-Mini`); el artefacto no define arquitectura generativa propia |
| Parametros totales | No disponible (los pesos de la lente v4 ocupan 109,47 MB; el modelo base no se distribuye en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los ficheros se publican en safetensors con componentes en fp16 |
| Idiomas soportados | No disponible en la model card; el entrenamiento de las rotaciones usa texto de Wikipedia en inglés según la descripción |
| Licencia | MIT |
| Formato de pesos | safetensors (`coda_v4_champion.safetensors`, `coda_v3_champion.safetensors`, `coda_mole_v2.safetensors`, `coda_bar_v1.safetensors`) |

## Arquitectura y entrenamiento

La lente v4 (`lenses.coda_v4_lens`) se aplica en diez visitas del modelo base: `[24, 36, 40, 41, 42, 43, 44, 45, 46, 47]`. Su diseño se divide en tres ramas según la norma y la dirección del vector `b0`. La rama de visión, con norma `||b0|| < 25.0`, no tiene parámetros entrenados ni ejecuta llamadas de 48 capas; usa una lectura contrastiva bit-exacta con `B=2`, `S=28`, `M=56 < 64`, Pass-1 `v*=24` y `reinject_p2=False`, cacheada por `(b0_sig, b1_sig, h_ref_sig)` y enrutada causalmente según `bs.shape[0]`. Esa rama fusiona una ganancia KL (`D_KL > 0.50` nats) con PMI positivo estricto (`delta0 = 2.0` sobre `obj0` con `a0=0.30`; `delta1 = 1.0` sobre `obj1b` con `a1=0.70`) y una marginalización canónica ASCII `c20_only(h_v)`.

La rama de texto con etiquetas think (`||b0|| >= 25.0` y `cos(b0, e_th_u) > 0.85`) aplica un blanqueado de Mahalanobis exacto no supervisado mediante Woodbury y factores propios `(Cov_th[v] + 1.0*I)^{-1} (h_v - mu_th[v])`, con cero etiquetas objetivo y error relativo fp16 menor que `1e-4` en los diez puntos de visita; después pasa por `lm.norm`, `lm_head` y una marginalización canónica de probabilidad con `scatter_add_` sobre `vocab.legal_mask`. La rama de texto sin etiquetas think aplica micro-rotaciones ortogonales puras `h_rot = unit_rms(h_v) @ Q_pre[v]` con `Q_pre ∈ O(d)` ajustadas por Regularized Orthogonal Procrustes (`alpha=1.0`) sobre `N=3.651` tokens `p44_entity` de Wikipedia, y rotaciones tardías `z_rot = lm.norm(c20(h_v, bs_v)) @ Q_late[v]` con `Q_late ∈ O(d)` ajustadas con `alpha=5.0` sobre `N=16.640` tokens de Wikipedia. La organización de la model card indica `Q ∈ O(d)` con `max|Q^T Q - I| < 5e-4` en fp16 y un régimen de entrenamiento descrito como «Zero-QA-Template Training» con rotaciones 100 % ortogonales sobre Wikipedia.

Las versiones anteriores conservan sus propios puntos de visita: v3 en `[24, 27, 29, 34, 42, 43, 44, 45, 46, 47]`, v2 en `[12, 24, 29, 34, 39, 42, 43, 44, 45]` y v1 en `[34, 36, 39, 43, 44, 45, 46]`. No se documenta información sobre dataset de preentrenamiento del modelo base, número de tokens, RLHF, DPO ni métodos de decodificación especulativa.

## Capacidades

- Lectura de estados ocultos intermedios de un transformer con bucles en diez puntos de visita definidos.
- Proyección de representaciones al espacio de vocabulario mediante `lm.norm` y `lm_head`, con marginalización de probabilidad canónica sobre la máscara legal del vocabulario.
- Separación condicional de ramas mediante umbral sobre la norma de `b0` (`25.0`) y similitud coseno con `e_th_u` (`0.85`).
- Blanqueado de Mahalanobis no supervisado para representaciones asociadas a etiquetas think.
- Rotaciones ortogonales ajustadas con Regularized Orthogonal Procrustes para los puntos de visita tardíos.
- Rama de visión sin parámetros entrenados con lectura contrastiva cacheada.
- Capacidad de generación de texto, razonamiento, código, matemáticas, tool calling o agentes: no disponible en este repositorio; depende del modelo base y no está documentada aquí.
- Capacidades multilingües: no disponibles; el material de entrenamiento descrito es Wikipedia en inglés.
- No se documenta thinking mode, visión generativa ni audio como capacidades del artefacto.

## Casos de uso

- Replicación de resultados del NDIF Looped Lens Challenge: cargar `coda_v4_champion.safetensors` con `lenses.coda_v4_lens` y verificar el hash SHA256 (`ebc16c5c7afc24a7447dab2ecf5a388020588cf188002bc5e42ec4ffd86a84e5`) para reproducir las métricas publicadas en el reto.
- Auditoría de la evolución representacional en transformers con bucles: inspeccionar los estados en `v ∈ {24, 36, 40, 41, 42, 43, 44, 45, 46, 47}` para estudiar cómo cambia la distribución de probabilidad sobre el vocabulario a lo largo de las iteraciones de reciclado.
- Investigación en interpretabilidad mecanística: usar las rotaciones ortogonales `Q_pre` y `Q_late` como controles que preservan la norma para aislar cambios de dirección de los cambios de escala en las representaciones.
- Análisis de trayectorias de pensamiento: aplicar la rama de blanqueado de Mahalanobis para estudiar segmentos delimitados por etiquetas think sin necesidad de etiquetas supervisadas, aprovechando los factores propios publicados con error fp16 menor que `1e-4`.
- Comparación de versiones de lentes: cargar v1, v2, v3 y v4 con sus respectivos puntos de visita para medir el efecto de añadir o retirar puntos de lectura sobre la fidelidad de la proyección al vocabulario.
- Estudio de fusión de señales multimodales: utilizar la rama de visión sin parámetros (`||b0|| < 25.0`) como línea base de contraste para evaluar cuánto aporta la información visual frente a la textual en la lectura de `c20`.
- Docencia y formación: emplear el repositorio como ejemplo trabajado de Procrustes ortogonal regularizado, blanqueado de Mahalanobis y marginalización de probabilidad con `scatter_add_` sobre una máscara de vocabulario legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye métricas internas de fidelidad de los factores propios (error relativo fp16 `< 1e-4`) y cotas de ortogonalidad (`max|Q^T Q - I| < 5e-4` en fp16), además de los umbrales de decisión de las ramas (`D_KL > 0.50` nats, `delta0 = 2.0`, `delta1 = 1.0`, `cota ||b0|| < 25.0`, `cos > 0.85`). No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM para la lente v4: 109,47 MB de pesos en safetensors; la huella efectiva incluye además el modelo base `thinkingmachines/Inkling-2-Mini`, cuyos requisitos no se detallan en la información disponible.
- El repositorio completo ocupa 1,1 GB; solo hay que materializar en memoria el fichero de la versión que se vaya a usar.
- Las lentes son matrices de dimensión `d × d` en fp16; su coste de cómputo es dos productos matriciales por visita (`h_v @ Q`), despreciable frente al coste de una pasada del modelo base.
- GPU recomendadas: no disponible. La información proporcionada no indica GPUs concretas ni si el conjunto cabe en GPU de consumo.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni servidores de inferencia; el formato safetensors requiere cargar los ficheros desde Python con un runtime que soporte tensores safetensors y el modelo base asociado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Parametros / tamano | Puntos de visita | Licencia | Disponibilidad |
|---|---|---|---|---|
| `coda_v4_champion.safetensors` | 109,47 MB (104,40 MiB) | `[24, 36, 40, 41, 42, 43, 44, 45, 46, 47]` | MIT | En este repositorio |
| `coda_v3_champion.safetensors` | 101,94 MB (97,22 MiB) | `[24, 27, 29, 34, 42, 43, 44, 45, 46, 47]` | MIT | En este repositorio |
| `coda_mole_v2.safetensors` | 170,5 MB | `[12, 24, 29, 34, 39, 42, 43, 44, 45]` | MIT | En este repositorio |
| `coda_bar_v1.safetensors` | 360,8 MB | `[34, 36, 39, 43, 44, 45, 46]` | MIT | En este repositorio |

No se dispone de información sobre lentes comparables de otros autores ni de resultados de rendimiento frente a terceros, por lo que la comparación con alternativas externas se considera no disponible.

## Limitaciones y advertencias

- El artefacto no es un modelo desplegable de forma autónoma: requiere cargar `thinkingmachines/Inkling-2-Mini` y un runner que implemente `lenses.coda_v4_lens` con la lógica de ramas descrita; sin ese código, los safetensors no producen predicciones.
- La lógica de enrutado depende de umbrales calibrados sobre el modelo base concreto (`||b0|| = 25.0`, `cos = 0.85`); cambiar el modelo base o el tokenizador invalida las suposiciones.
- Las rotaciones `Q_pre` y `Q_late` y los factores de blanqueado están ajustados sobre muestras de Wikipedia en inglés (`N=3.651` tokens `p44_entity` y `N=16.640` tokens); el comportamiento fuera de ese dominio o en otros idiomas no está documentado y presumiblemente degrada.
- La rama de visión se describe como bit-exacta solo bajo configuraciones muy específicas (`B=2`, `S=28`, `M=56 < 64`, Pass-1 `v*=24`, `reinject_p2=False`); otros valores de lote o secuencia activan rutas alternativas (`bs.shape[0] >= 3` frente a `== 2`) que pueden comportarse de forma distinta.
- Riesgo de alucinación: la marginalización de probabilidad con `scatter_add_` sobre `vocab.legal_mask` redistribuye masa de forma determinista; los tokens fuera de la máscara legal se ignoran, lo que puede ocultar fallos del modelo base.
- La norma `||b0||` y las similitudes coseno citadas son cotas empíricas de la model card; no se aportan curvas de calibración ni análisis de sensibilidad de las ramas.
- Licencia MIT: permite uso comercial con obligaciones de atribución mínimas, pero la licencia del modelo base `thinkingmachines/Inkling-2-Mini` no se especifica en la información disponible y debe verificarse por separado antes de cualquier explotación.
- Verificar los hashes SHA256 antes de usar los pesos, ya que la model card los publica como mecanismo de integridad.
- No hay datos de evaluación externa independiente, sesgos medidos ni análisis de fallos; cualquier uso productivo con estos artefactos requeriría validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abayb/inkling2-looped-lens
- Reto NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Modelo base citado: `thinkingmachines/Inkling-2-Mini` (no se proporciona URL directa en la información disponible)
