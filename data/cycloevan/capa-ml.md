# cycloevan/capa-ml

## Resumen

capa-ml es un repositorio de artefactos de investigación publicado por el usuario cycloevan en Hugging Face, orientado al análisis de malware con la herramienta capa (Mandiant) y el conjunto de datos EMBER2024. No se trata de un modelo de lenguaje ni de un modelo generativo al uso: es un espacio de trabajo que agrupa salidas de experimentos, tablas derivadas y, a partir de la fase 3, modelos entrenados para tareas de clasificación o extracción de capacidades sobre binarios PE.

El repositorio se describe explicitamente como una copia de seguridad privada ("private backup") del código y del historial de un proyecto alojado en un repositorio de GitHub privado. Cada copia de seguridad se realiza mediante un script (`experiments/hf_backup.py`) en un commit concreto, y los manifiestos en `manifests/` registran los ficheros con sus hashes sha256. La última copia documentada corresponde al commit `73b2fc4`, con 489 ficheros y 24,87 GB en alcance.

Su relevancia es limitada fuera del ámbito de la investigación en seguridad: no hay model card descriptiva del modelo en sí, no se declaran parámetros, arquitectura ni benchmarks, y el repositorio ocupa 81,4 GB. Para un desarrollador o investigador externo, el interés está en comprender cómo se estructuran los artefactos de un pipeline de análisis de malware basado en capa y EMBER2024, no en desplegar el modelo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (el repositorio contiene `models/` a partir del paso 3, sin formato declarado) |

Datos adicionales del repositorio: ID `cycloevan/capa-ml`, autor `cycloevan`, tamano del repo 81,4 GB, tags `malware-analysis`, `capa`, `ember2024`, `license:other`, `region:us`, 0 descargas, 1 like, pipeline no disponible. Creado el 2026-10-27, actualizado el 2026-12-24.

## Arquitectura y entrenamiento

No se publica informacion sobre la arquitectura del modelo. La model card describe unicamente la organizacion del repositorio y el proceso de copia de seguridad:

| Ruta | Contenido |
|---|---|
| `results/` | salidas de experimentos por paso (`step1/`, `step2/`, `pilots/`, `gate/`, `eda_*` y posteriores `step3/`) |
| `data/processed/` | tablas derivadas (metadatos de binarios, huellas de capa, memmap de caracteristicas EMBER-PE) |
| `models/` | modelos entrenados por paso (desde el paso 3 en adelante) |
| `manifests/` | un JSON por copia de seguridad |

La fuente de datos es EMBER2024 / EMBER2024-capa, alojada en Hugging Face Hub y no copiada en este repositorio. Se indica explicitamente que ningun binario se ejecuta ni se almacena. El repositorio de codigo e historial (`https://github.com/seok-hee97/capa-ml`) es privado.

No hay informacion sobre volumen de tokens, composicion del dataset de entrenamiento, tecnicas de ajuste (RLHF, DPO) ni innovaciones tecnicas. La unica innovacion metodologica identificable es el propio proceso de trazabilidad: cada copia de seguridad queda vinculada a un commit de git y a un manifiesto con sha256 de cada fichero.

## Capacidades

- No se describen capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- El proposito declarado del proyecto es el analisis de malware con capa y EMBER2024, lo que sugiere clasificacion o extraccion de capacidades sobre binarios PE, aunque los modelos concretos no estan documentados.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte para agentes o razonamiento multi-paso.
- No se declaran capacidades multilingues.
- No se declara modo thinking ni capacidades multimodales.

## Casos de uso

- Investigacion academica en deteccion de malware: el repositorio sirve como referencia para estructurar un pipeline experimental sobre EMBER2024 y capa, con salidas por fase y trazabilidad de cada copia de seguridad mediante manifiestos con sha256.
- Reproducibilidad de experimentos: los manifiestos en `manifests/` permiten verificar la integridad de cada conjunto de resultados y vincularlo al commit de git correspondiente.
- Ingenieria de caracteristicas sobre binarios PE: `data/processed/` contiene tablas derivadas con metadatos de binarios, huellas de capa y el memmap de caracteristicas EMBER-PE, reutilizables como entrada para modelos de clasificacion.
- Auditoria de flujos de analisis estatico: el repositorio documenta que no se ejecuta ni almacena ningun binario, lo que puede servir de plantilla para disenos con restricciones legales o de seguridad equiparables.
- Comparacion de fases de experimentacion: la estructura `step1/`, `step2/`, `pilots/`, `gate/`, `step3/` permite rastrear decisiones metodologicas entre iteraciones del proyecto.
- Formacion de equipos de seguridad: el material sirve como ejemplo documentado de organizacion de artefactos de investigacion de gran tamano (81,4 GB) en Hugging Face Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifica VRAM para inferencia; al no conocerse la arquitectura ni el tamano del modelo, no es posible estimarla.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito de almacenamiento: el repositorio ocupa 81,4 GB, con 24,87 GB correspondientes a la ultima copia de seguridad documentada (489 ficheros).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables. Se trata de un repositorio de artefactos de investigacion con datos insuficientes (sin arquitectura, parametros ni benchmarks declarados) para establecer una comparacion tecnica fiable con otros modelos o proyectos.

## Limitaciones y advertencias

- Licencia `other`: las condiciones de uso no estan detalladas en la informacion disponible, por lo que no se puede confirmar si se permite uso comercial. Habria que consultar el texto de licencia en el repositorio antes de cualquier uso.
- El repositorio se declara explicitamente como "private backup"; el codigo y el historial estan en un repositorio de GitHub privado, de modo que no es posible auditar la metodologia de entrenamiento.
- No hay model card tecnica: se desconocen arquitectura, parametros, contexto, datos de entrenamiento y rendimiento.
- Los modelos solo aparecen a partir del paso 3 y no se documenta su formato de pesos, por lo que no se puede garantizar su carga en frameworks estandar.
- No se declarn idiomas soportados; la tipologia de datos (binarios PE y metadatos) hace inaplicable la cuestion multilingue, pero no se puede asumir ningun comportamiento concreto.
- El proyecto manipula metadatos de malware; aunque se afirma que no se ejecutan ni almacenan binarios, cualquier reutilizacion de los datos debe evaluar los riesgos legales y de seguridad aplicables.
- Riesgo de alucinacion y sesgos: no evaluables, al no tratarse de un modelo generativo documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cycloevan/capa-ml
- Repositorio de codigo (privado): https://github.com/seok-hee97/capa-ml
- Manifiesto de la ultima copia de seguridad: `manifests/20261224T115427Z_73b2fc4.json`
- Fuente de datos: EMBER2024 / EMBER2024-capa en Hugging Face Hub (no copiada en este repositorio; enlace concreto no disponible)
