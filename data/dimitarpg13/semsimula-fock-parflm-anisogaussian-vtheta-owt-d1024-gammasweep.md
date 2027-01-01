# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep

## Resumen

`dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep` es un experimento de investigación publicado por el usuario de Hugging Face dimitarpg13 dentro de la familia SemSimula. Se trata de un barrido de coeficiente de amortiguamiento (gamma sweep) con ocho checkpoints de 3.000 pasos de entrenamiento cada uno, uno por cada valor de gamma en {0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50}, sobre la arquitectura Fock-PARFLM v2.1 con potencial gaussiano anisotrópico dependiente de la profundidad (V_theta) y regularización de acoplamiento de Fock, escalada a dimensión d=1024 y L=16 capas y entrenada sobre OpenWebText.

El modelo no es un transformer: carece de bloques de atención y se formula como un modelo de lenguaje conservativo basado en energía, con dinámica lagrangiana, espacio de Fock, canales xi múltiples, enrutamiento disperso y residual geodésico sobre una métrica de Jacobi. El autor lo presenta explícitamente como un modelo de diagnóstico, no como un modelo final entrenado: sirve para seleccionar el coeficiente de amortiguamiento de una futura ejecución completa de 100.000 pasos a esta escala.

Su relevancia es metodológica: junto al barrido de perplejidad, cada checkpoint se evalúa con un residual geodésico amortiguado en forma cerrada, y el autor documenta en la propia model card una corrección en la que retira la interpretación de los checkpoints como trayectorias geodésicas, manteniendo únicamente los resultados de ranking (el mínimo de perplejidad y el mínimo del residual coinciden en gamma = 0.050).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM v2.1, no transformer, sin bloques de atencion; modelo conservativo basado en energia con espacio de Fock, potencial gaussiano anisotropico dependiente de profundidad (V_theta), canales xi multiples, enrutamiento disperso y residual geodesico sobre metrica de Jacobi |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE; se menciona enrutamiento disperso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (el repo es de libreria pytorch; no se detalla el formato de los ficheros de pesos) |

Otros datos del repositorio: tamano del repo 34,9 GB, 75 descargas, 0 likes, pipeline `text-generation`, creado el 2026-08-18 y actualizado el 2027-01-01.

## Arquitectura y entrenamiento

La arquitectura es una propuesta de investigación de tipo Fock-PARFLM (Fock space + PARF) que sustituye el bloque de atención por una dinámica conservativa derivada de un potencial escalar V_theta. El potencial es una mezcla gaussiana anisotrópica con precisión de rango bajo, acotado, con gradiente analítico; la model card cita ademas conceptos de mecanica lagrangiana, registros virtuales, canal inverso, conservatividad controlada, geometria riemanniana, geodesicas riemannianas, residual geodesico y metrica de Jacobi. La variante concreta de este repositorio es la de potencial V_theta gaussiano anisotrópico condicionado por profundidad y por múltiples contextos, con regularización de acoplamiento de Fock.

El entrenamiento se hizo sobre el split de validación/entrenamiento de Skylion007/openwebtext en inglés, a d=1024 y L=16, con ocho ejecuciones cortas de 3.000 pasos, una por cada gamma del barrido. El autor advierte que estos checkpoints están apenas entrenados (perplejidad entre 244 y 298) y que la geometría medida está cerca de la de inicialización. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Cada checkpoint se puntuó además con un residual geodésico amortiguado calculado en forma cerrada; la model card incluye una corrección (2026-09-26) que retira la lectura de los checkpoints como trayectorias geodésicas: el residual medido va de 1,207 a 2,295 y ninguno de los ocho checkpoints queda por debajo del valor nulo de calibración.

## Capacidades

- Generación de texto en inglés mediante un pipeline de `text-generation`.
- Modelo de lenguaje de investigación con formulación física (energía, lagrangiano, potencial escalar) y gradiente analítico del potencial.
- Enrutamiento disperso y canales xi múltiples como mecanismos internos de la arquitectura.
- Diagnóstico geométrico: cálculo del residual geodésico amortiguado R-bar(gamma) sobre la métrica de Jacobi inducida por el potencial aprendido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Selección de hiperparámetros de amortiguamiento: el repositorio existe para comparar ocho valores de gamma y elegir el que minimiza la perplejidad de validación (gamma = 0.050 en este barrido) antes de lanzar un entrenamiento completo de 100.000 pasos a d=1024, L=16.
- Investigación en arquitecturas sin atención: sirve como referencia reproducible de un modelo de lenguaje basado en energía con potencial gaussiano anisotrópico, útil para comparar con transformers de escala equivalente en términos de perplejidad por paso de entrenamiento.
- Estudio de dinámica conservativa en redes neuronales: los checkpoints permiten analizar trayectorias de estados ocultos, residual geodésico y efecto del amortiguamiento sobre la geometría inducida por V_theta.
- Validación de diagnósticos geométricos: el autor publica un script de calibración (`geodesic_residual_calibration.py`) que permite comprobar si un residual dado detecta o no una geodésica conocida; el repositorio es un caso de uso de ese procedimiento de calibración.
- Reproducción de experimentos de la familia SemSimula: los ocho checkpoints completos permiten replicar el barrido de perplejidad y el análisis de residual sin volver a entrenar.
- Docencia y divulgación técnica: ejemplo concreto de formulación lagrangiana de un modelo de lenguaje, con material para explicar espacio de Fock, métrica de Jacobi y residual geodésico.
- Generación de texto en inglés: uso posible del pipeline `text-generation`, aunque la calidad es baja por el entrenamiento de solo 3.000 pasos (perplejidad de validación 244,23 en el mejor caso).

## Benchmarks y rendimiento

| Metrica | Dataset | Valor | Notas |
|---|---|---|---|
| Perplejidad de validacion | OpenWebText (split validation) | 244,23 | Mejor de 8 candidatos del barrido de gamma, con gamma = 0.05; barrido corto de 3.000 pasos, no es un modelo totalmente entrenado; no verificado |

El autor indica que la perplejidad del conjunto de checkpoints de 3.000 pasos se mueve en el rango 244–298. El residual geodésico R-bar medido va de 1,207 a 2,295, con 0 de 8 checkpoints por debajo del valor nulo de calibración. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 34,9 GB en disco, lo que da una cota inferior del espacio de almacenamiento necesario para los ocho checkpoints completos; no se detalla el tamano de un único checkpoint ni la precisión de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; con un repo de 34,9 GB para ocho checkpoints y d=1024, L=16, es previsible que un solo checkpoint completo no quepa en GPUs de consumo sin cuantización o carga parcial, pero el dato no está confirmado.
- Opciones de despliegue: la model card solo declara `library_name: pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer con bloques de atención es improbable que funcionen sin adaptación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep | no disponible | no disponible | PPL 244,23 en OpenWebText (3.000 pasos, mejor de 8 gammas) | cc-by-4.0 | Hugging Face, repo de 34,9 GB, 75 descargas |
| semsimula-fock-parflm-anisogaussian-vtheta | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base de la familia citado en la model card) |
| semsimula-fock-parflm-depthcond-vtheta-openwebtext (barrido isotropico d=1024) | no disponible | no disponible | no disponible; solo completo 4 de 8 candidatos | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a lo que la model card cita explícitamente.

## Limitaciones y advertencias

- No es un modelo final entrenado: los checkpoints tienen 3.000 pasos y perplejidades de 244 a 298, cercanas a la inicialización; no deben usarse en producción.
- Corrección publicada por el autor (2026-09-26): el residual codificado no puede detectar una geodésica en este régimen; se omite el término de reparametrización y la energía E queda congelada en la capa 0. Todos los checkpoints quedan por encima del valor nulo y ninguno mejora al anadir los términos de Christoffel y amortiguamiento.
- Se retira la lectura de los checkpoints como trayectorias geodésicas y la noción de checkpoint "geométricamente fiel" en términos absolutos; solo se mantienen los resultados de ranking (mínimo de PPL y de R-bar en gamma = 0.050).
- El valor gamma_geo se agrupa en 0,96–0,98 con independencia de gamma de entrenamiento y de anchura; el autor lo atribuye a un artefacto del diagnóstico, no a una propiedad del modelo.
- Sesgos conocidos: no disponible; el entrenamiento usa OpenWebText en inglés, con los sesgos habituales de ese corpus.
- Riesgo de alucinación: alto por el bajo nivel de entrenamiento y la perplejidad elevada.
- Idioma: solo inglés según el campo `language`.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el estado de investigación del modelo desaconseja cualquier despliegue real.
- El repo de 34,9 GB contiene ocho checkpoints completos, lo que complica el almacenamiento y la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d1024-gammasweep
- Modelo base citado: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Barrido isotrópico d=1024 citado: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta-openwebtext
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
- Script de calibración del residual geodésico: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Nota de experimentos geodésicos con CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
